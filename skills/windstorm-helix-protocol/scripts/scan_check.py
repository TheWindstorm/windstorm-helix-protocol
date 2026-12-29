#!/usr/bin/env python3
"""Check a helix scan against the strand, and optionally its not-verified list and roles table.

Usage:
  scan_check.py SCAN.md PLAN.md [--not-verified FILE] [--roles FILE]

Checks the scan table and its cells, the live-check time on each Usable?
cell, the numeric-score ban, and whether each row counts as built. Rule G6.11
checks that the scan has one row per live codon of the strand (a codon not
marked removed), no ID with two rows, and no row for a codon that is not live.
With --not-verified, the list must match the rows that hold "unable to verify".
With --roles, every row's strand version must match the version on the
strand's version line.

Each finding is one line: "RULE line N: message", or "RULE: message" when no
line applies. A file that cannot be read is never a pass: it is named on
stderr as "scan_check: cannot read PATH: REASON". An optional input that cannot be
read is not judged (its check says so on stderr); the rest is read. Exit codes: 0 no
findings, 1 findings, 2 usage or read error. This script only reads files.
"""

import os
import sys

FLOOR = (3, 9)
if sys.version_info < FLOOR:
    if sys.stderr is not None:
        try:
            print("scan_check: needs Python 3.9 or newer; this is {}.{}.{}".format(
                *sys.version_info[:3]), file=sys.stderr)
            print("Next: run it with Python 3.9 or newer.", file=sys.stderr)
            sys.stderr.flush()
        except OSError as error:  # R54: only a reader that has stopped (EPIPE, or EINVAL as Windows gives it)
            if not isinstance(error, BrokenPipeError) and error.errno != 22:
                raise
            os.dup2(os.open(os.devnull, os.O_WRONLY), 2)
    sys.exit(2)

import argparse
import re
import shlex
import unicodedata

CHECKS = ("G6.1", "G6.2", "G6.8", "G6.9", "G6.11", "G7.4")

BLANKS = " \t"  # the only blanks in Markdown and YAML (G10.21): a space and a TAB
SHOWN = ("Cc", "Cf", "Cs", "Zl", "Zp")
NOTE = " (shown changed: it held a character that is not printed as it is)"
BACKSLASH = chr(92)


def shown(text):
    """The text with each character a reader cannot see or cannot tell apart, each backtick and each $( written as an escape.

    Characters of class Zs other than U+0020 (a no-break space, U+3000, a thin space) are escaped too (G10.16).

    Returns (text, changed). The escape is four lower-case hex digits, or eight above U+FFFF.
    """
    out = []
    changed = False
    for index, char in enumerate(text):
        if (unicodedata.category(char) in SHOWN or char == "`"
                or (unicodedata.category(char) == "Zs" and char != " ")
                or (char == "(" and index > 0 and text[index - 1] == "$")):
            code = ord(char)
            out.append(BACKSLASH + ("U%08x" % code if code > 0xFFFF else "u%04x" % code))
            changed = True
        else:
            out.append(char)
    return "".join(out), changed


EINVAL = 22  # R54: the errno Windows gives a write to a reader that has stopped; EPIPE comes as BrokenPipeError


class Sink:
    """R54: where a stream closed before the run (None in Python) goes. It takes every line and keeps none."""

    def write(self, text):
        return len(text)

    def flush(self):
        pass

    def reconfigure(self, **settings):
        pass


def keep_streams():
    """R54: a stream closed before the run becomes a Sink, so each line still ends with its own code."""
    if sys.stdout is None:
        sys.stdout = Sink()
    if sys.stderr is None:
        sys.stderr = Sink()


def let_go(error, stream):
    """R54: a write that failed because its reader has stopped points the stream's descriptor at the null device, so
    the program ends with the code its words promise. Any other error, a full disk's for one, is raised."""
    if not isinstance(error, BrokenPipeError) and error.errno != EINVAL:
        raise error
    os.dup2(os.open(os.devnull, os.O_WRONLY), stream.fileno())


def flush_streams():
    """R54: the flush Python makes at exit, made here first, so a reader that has stopped is let go."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except OSError as error:
            let_go(error, stream)


def say(line, err=False):
    """Print one line through shown(). Every line a script prints goes through here."""
    text, changed = shown(line)
    if changed:
        text += NOTE
    stream = sys.stderr if err else sys.stdout
    try:
        print(text, file=stream)
    except OSError as error:
        let_go(error, stream)


class Parser(argparse.ArgumentParser):
    """An argument parser whose usage, help and error lines all go through say()."""

    def error(self, message):
        for line in self.format_usage().rstrip("\n").split("\n"):
            say(line, err=True)
        say("{}: error: {}".format(self.prog, message), err=True)
        say("Next: run it with --help to see what it takes.", err=True)
        sys.exit(2)

    def print_help(self, file=None):
        for line in self.format_help().rstrip("\n").split("\n"):
            say(line)

    def print_usage(self, file=None):
        for line in self.format_usage().rstrip("\n").split("\n"):
            say(line)


def first_bad_byte(path):
    """The offset of the first byte that is not UTF-8, counted in bytes of the whole file."""
    with open(path, encoding="latin-1", newline="") as handle:
        raw = handle.read().encode("latin-1")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError as error:
        return error.start
    return 0


def read_person(path, replace=False):
    """(text, offset). The offset is None when the file is UTF-8; with replace, the text is read around bad bytes."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), None
    except UnicodeDecodeError:
        offset = first_bad_byte(path)
    if not replace:
        return None, offset
    with open(path, encoding="utf-8", errors="replace", newline="") as handle:
        return handle.read(), offset


LINE_END_RE = re.compile(r"\r\n|\r|\n")


def person_lines(text):
    """The lines, cut at CRLF, a lone CR or a line feed, and at nothing else (G10.21)."""
    return LINE_END_RE.split(text)


def not_utf8(path, offset, tail=", so it was not read"):
    """Name a file that is not UTF-8 text, on standard error."""
    say("{} is not UTF-8 text (its first bad byte is at offset {}){}".format(path, offset, tail), err=True)
    say("Next: save " + shlex.quote(path) + " as UTF-8 text, then run the check again.", err=True)


def cannot_read(path, reason):
    """Name a file that cannot be read, and the one next step, on standard error (G10.23)."""
    say("scan_check: cannot read {}: {}".format(path, reason), err=True)
    say("Next: check that " + shlex.quote(path) + " exists and this account can read it, then run the check again.",
        err=True)


SCAN_COLUMNS = ["ID", "Feature", "Backend", "Frontend", "Usable?", "Fold"]
ROLES_COLUMNS = ["Agent", "Strand version", "Differences"]
CHECKED_COLUMNS = ["Backend", "Frontend", "Usable?", "Fold"]
CELL_RE = re.compile(r"^(built|partial|missing|unable to verify)(?:: (.+))?$")
CHECK_TIME_RE = re.compile(r"^(.+) @ (\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})Z$")
ID_RE = re.compile(r"^G\d+\.\d+$")
DIVIDER_RE = re.compile(r"^:?-+:?$")
PLAN_VERSION_RE = re.compile(r"^\*\*Plan version (\d+\.\d+) ")
CODON_PARA_RE = re.compile(r"^\*\*(G\d+\.\d+) (.*)$")
REMOVED_RE = re.compile(r"^Removed in plan \d+\.\d+:")
NOT_VERIFIED_RE = re.compile(r"^- (G\d+\.\d+): (.+)$")
SCORE_RES = [
    re.compile(r"\d\s*%"),
    re.compile(r"\b\d+(?:\.\d+)?\s*/\s*\d+(?:\.\d+)?\b"),
    re.compile(r"\b\d+(?:\.\d+)?\s+out\s+of\s+\d+(?:\.\d+)?\b"),
]


def split_row(line):
    """The cells of a table row, without the outer bars."""
    body = line.strip(BLANKS)
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [cell.strip(BLANKS) for cell in body.split("|")]


def find_table(lines, columns):
    """Rows (line number, cells) of the first table with these header cells, or None."""
    for index, line in enumerate(lines):
        if not line.strip(BLANKS).startswith("|") or split_row(line) != columns:
            continue
        rows = []
        for position in range(index + 1, len(lines)):
            text = lines[position]
            if not text.strip(BLANKS).startswith("|"):
                break
            cells = split_row(text)
            if all(DIVIDER_RE.match(cell) for cell in cells):
                continue
            rows.append((position + 1, cells))
        return rows
    return None


def valid_check(evidence):
    """True when the text reads '<check> @ YYYY-MM-DDTHH:MMZ' with a real date and clock time."""
    if not evidence:
        return False
    match = CHECK_TIME_RE.match(evidence)
    if not match:
        return False
    month, day = int(match.group(3)), int(match.group(4))
    hour, minute = int(match.group(5)), int(match.group(6))
    return 1 <= month <= 12 and 1 <= day <= 31 and hour <= 23 and minute <= 59


def parse_cell(cell):
    """(mark, evidence) for a valid cell, or None."""
    match = CELL_RE.match(cell)
    if not match:
        return None
    return match.group(1), match.group(2)


def check_scan(lines, findings):
    """Rules G6.1, G6.2 and G6.9. Returns the valid rows as {ID: (line, {column: cell})}."""
    def add(rule, line, message):
        findings.append((rule, line, message))

    rows = find_table(lines, SCAN_COLUMNS)
    if rows is None:
        add("G6.1", None, "no scan table with the columns ID, Feature, Backend, Frontend, Usable?, Fold")
        return {}

    valid = {}
    for number, cells in rows:
        if len(cells) != len(SCAN_COLUMNS):
            add("G6.1", number, f"row has {len(cells)} cells, it needs {len(SCAN_COLUMNS)}")
            continue
        row = dict(zip(SCAN_COLUMNS, cells))
        if not ID_RE.match(row["ID"]):
            add("G6.1", number, f"ID '{row['ID']}' is not a codon ID such as G1.1")
            continue
        if not row["Feature"]:
            add("G6.1", number, f"row {row['ID']} has no Feature")

        row_ok = True
        for column in CHECKED_COLUMNS:
            cell = row[column]
            if cell == "-" and column in ("Backend", "Frontend"):
                continue
            parsed = parse_cell(cell)
            if parsed is None:
                row_ok = False
                add("G6.1", number, f"row {row['ID']} {column} is not a mark: built, partial, missing or unable to verify")
                continue
            mark, evidence = parsed
            if column == "Usable?" and mark in ("built", "partial", "missing"):
                if not valid_check(evidence):
                    add("G6.2", number,
                        f"row {row['ID']} Usable? is {mark} but has no check and time "
                        "(<mark>: <check> @ YYYY-MM-DDTHH:MMZ)")

        if row_ok:
            valid[row["ID"]] = (number, row)
            not_built = []
            for column in CHECKED_COLUMNS:
                if row[column] == "-":
                    continue
                mark = parse_cell(row[column])[0]
                if mark != "built":
                    not_built.append(f"{column} is {mark}")
            if not_built:
                add("G6.9", number, f"{row['ID']} is not built: {', '.join(not_built)}")

    for index, line in enumerate(lines, start=1):
        for pattern in SCORE_RES:
            if pattern.search(line):
                add("G6.1", index, "numeric score found; the scan has no numeric scores")
                break
    return valid


def live_codons(plan_lines):
    """The IDs of the plan's codon paragraphs that are not marked removed."""
    live = set()
    for line in plan_lines:
        match = CODON_PARA_RE.match(line)
        if match and not REMOVED_RE.match(match.group(2)):
            live.add(match.group(1))
    return live


def codon_sort_key(codon_id):
    """Sort key so that G2.1 comes before G10.1."""
    return tuple(int(part) for part in codon_id[1:].split("."))


def check_plan_rows(scan_lines, plan_lines, findings):
    """Rule G6.11: one scan row per live codon, no ID twice, no row for a codon that is not live.

    When the scan has no table at all, G6.1 already reports it, so this check stays quiet.
    """
    def add(rule, line, message):
        findings.append((rule, line, message))

    rows = find_table(scan_lines, SCAN_COLUMNS)
    if rows is None:
        return

    live = live_codons(plan_lines)
    first_line = {}
    doubled = set()
    for number, cells in rows:
        row_id = cells[0] if cells else ""
        if row_id in first_line:
            if row_id not in doubled:
                doubled.add(row_id)
                add("G6.11", number, f"{row_id} has two rows, the first is on line {first_line[row_id]}")
        else:
            first_line[row_id] = number
        if row_id not in live:
            add("G6.11", number, f"row {row_id or '(no ID)'} is not a live codon in the plan")

    for row_id in sorted(live - set(first_line), key=codon_sort_key):
        add("G6.11", None, f"{row_id} is a live codon with no row in the scan")


def check_not_verified(valid_rows, lines, findings):
    """Rule G6.8: the list names each row with an unable-to-verify cell, and no other row."""
    def add(rule, line, message):
        findings.append((rule, line, message))

    expected = {}
    for row_id, (_, row) in valid_rows.items():
        cells = [column for column in CHECKED_COLUMNS
                 if row[column] != "-" and parse_cell(row[column])[0] == "unable to verify"]
        if cells:
            expected[row_id] = ", ".join(cells)

    listed = {}
    for number, line in enumerate(lines, start=1):
        if not line.startswith("- "):
            continue
        match = NOT_VERIFIED_RE.match(line)
        if not match:
            add("G6.8", number, "not a line of the form '- <ID>: <cells>'")
            continue
        if match.group(1) in listed:
            add("G6.8", number, f"{match.group(1)} is listed twice")
            continue
        listed[match.group(1)] = (number, match.group(2))

    for row_id, cells in expected.items():
        if row_id not in listed:
            add("G6.8", None, f"{row_id} is missing from the list (expected '- {row_id}: {cells}')")
        elif listed[row_id][1] != cells:
            add("G6.8", listed[row_id][0], f"{row_id} lists '{listed[row_id][1]}', the scan says '{cells}'")
    for row_id, (number, _) in listed.items():
        if row_id not in expected:
            add("G6.8", number, f"{row_id} is listed but its row has no unable-to-verify cell")


def check_roles(plan_lines, roles_lines, findings):
    """Rule G7.4: each row's strand version is the version on the strand's version line."""
    def add(rule, line, message):
        findings.append((rule, line, message))

    version = None
    for line in plan_lines:
        match = PLAN_VERSION_RE.match(line)
        if match:
            version = match.group(1)
            break
    if version is None:
        add("G7.4", None, "the strand has no version line to compare against")

    rows = find_table(roles_lines, ROLES_COLUMNS)
    if rows is None:
        add("G7.4", None, "no roles table with the columns Agent, Strand version, Differences")
        return
    for number, cells in rows:
        if len(cells) != len(ROLES_COLUMNS):
            add("G7.4", number, f"row has {len(cells)} cells, it needs {len(ROLES_COLUMNS)}")
            continue
        if version is not None and cells[1] != version:
            add("G7.4", number, f"{cells[0]} has strand version {cells[1]}, the strand is {version}")


class CannotRead(Exception):
    """A file the script was asked to check could not be read."""

    def __init__(self, path, error):
        super().__init__(path)
        self.path = path
        self.reason = getattr(error, "strerror", None) or str(error)


UNREAD = []  # files that were not read: the exit is 2


class NotUtf8(Exception):
    """A file the script was asked to check is not UTF-8 text."""

    def __init__(self, path, offset):
        super().__init__(path)
        self.path = path
        self.offset = offset


def read_lines(path):
    try:
        text, offset = read_person(path)
    except OSError as error:
        raise CannotRead(path, error)
    if offset is not None:
        raise NotUtf8(path, offset)
    return person_lines(text)


def read_optional(path, rule):
    """Lines of an optional input, or None when it cannot be read: it is named, listed in UNREAD and not judged."""
    try:
        return read_lines(path)
    except NotUtf8 as problem:
        not_utf8(problem.path, problem.offset)
    except CannotRead as problem:
        cannot_read(problem.path, problem.reason)
    UNREAD.append(path)
    say(f"{rule}: not judged, because {shlex.quote(path)} could not be read", err=True)
    return None


def main(argv=None):
    keep_streams()  # R54: before any line
    # UTF-8 on every system: a pipe on Windows is otherwise the code page (G10.43). backslashreplace never raises.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = Parser(
        description="Check a helix scan against the strand. Reads files only."
    )
    parser.add_argument("scan", help="path to the scan (scan.md)")
    parser.add_argument("plan", help="path to the strand (PLAN.md)")
    parser.add_argument("--not-verified", metavar="FILE",
                        help="check the not-verified list against the scan")
    parser.add_argument("--roles", metavar="FILE",
                        help="check the roles table against the strand version")
    args = parser.parse_args(argv)

    try:
        scan_lines = read_lines(args.scan)
        plan_lines = read_lines(args.plan)
    except NotUtf8 as problem:
        not_utf8(problem.path, problem.offset)
        return 2
    except CannotRead as problem:
        cannot_read(problem.path, problem.reason)
        return 2
    not_verified_lines = read_optional(args.not_verified, "G6.8") if args.not_verified else None
    roles_lines = read_optional(args.roles, "G7.4") if args.roles else None

    findings = []
    valid_rows = check_scan(scan_lines, findings)
    check_plan_rows(scan_lines, plan_lines, findings)
    if not_verified_lines is not None:
        check_not_verified(valid_rows, not_verified_lines, findings)
    if roles_lines is not None:
        check_roles(plan_lines, roles_lines, findings)

    for rule, line, message in findings:
        if line is not None:
            say(f"{rule} line {line}: {message}")
        else:
            say(f"{rule}: {message}")
    if UNREAD:
        return 2
    return 1 if findings else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        flush_streams()
