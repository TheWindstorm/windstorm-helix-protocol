#!/usr/bin/env python3
"""Check a skill folder: name and place, description, length, sections, links and by-hand steps.

Usage:
  skill_check.py SKILL_DIR

Rules: G2.1 name and place, G2.2 description, G2.3 under 500 lines, G2.4
level-2 sections in order, G2.5 links resolve and the four chapters are linked.
Rule INV4 checks that every rule ID in the CHECKS tuple of each script in
scripts/ appears in a "## By hand" section of a chapter in references/.

Each finding is one line: "RULE line N: message", or "RULE: message" when no
line applies. A file or folder that cannot be read is never a pass: it is
named on stderr as "skill_check: cannot read PATH: REASON", the rest is read, and a
check that needs it says "not judged, because PATH could not be read" on stderr.
Exit codes: 0 no findings, 1 findings, 2 usage or read error (also when a file
was not read). This script only reads files.
"""

import os
import sys

FLOOR = (3, 9)
if sys.version_info < FLOOR:
    if sys.stderr is not None:
        try:
            print("skill_check: needs Python 3.9 or newer; this is {}.{}.{}".format(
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

CHECKS = ("G2.1", "G2.2", "G2.3", "G2.4", "G2.5", "INV4", "G10.21")

CHAPTERS = [
    "references/encode.md",
    "references/build.md",
    "references/verify-repair.md",
    "references/replicate.md",
]
H2_ORDER = [
    "When to use it",
    "Starting",
    "Principles",
    "The five phases",
    "Conduct",
    "Checkpoints",
    "Calls only the human makes",
    "Without scripts",
    "Leaving",
]
KINDS = ["platform", "tool", "plugin", "film", "book", "business"]
LINK_RE = re.compile(r"\]\(([^)]+)\)")
CHECKS_RE = re.compile(r"^CHECKS = \(([^)]*)\)", re.M)
QUOTED_RE = re.compile(r"[\"']([^\"']+)[\"']")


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
        for line in self.format_usage().rstrip("\n").split("\n"): say(line, err=True)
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
    say("skill_check: cannot read {}: {}".format(path, reason), err=True)
    say("Next: check that " + shlex.quote(path) + " exists and this account can read it, then run the check again.",
        err=True)


UNREAD = []  # files and folders that were not read: the exit is 2
FRONTMATTER_KINDS = (0x85, 0x2028, 0x2029, 0x0D)  # NEL, LS, PS, and a lone CR (G10.21)


def frontmatter(lines):
    """Fields of the --- block at the top of a file, or {} when there is none."""
    if not lines or lines[0].strip(BLANKS) != "---":
        return {}
    fields = {}
    for line in lines[1:]:
        if line.strip(BLANKS) == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip(BLANKS)] = value.strip(BLANKS).strip('"')
    return fields


def check_name_and_place(folder, fields, findings):
    """Rule G2.1: frontmatter name equals the folder name, and license is Apache-2.0."""
    name = os.path.basename(os.path.abspath(folder))
    if fields.get("name") != name:
        findings.append(("G2.1", None,
                         f"frontmatter name is '{fields.get('name')}', the folder is '{name}'"))
    if "license" not in fields:
        findings.append(("G2.1", None, "frontmatter has no license field"))
    elif fields["license"] != "Apache-2.0":
        findings.append(("G2.1", None, f"license is '{fields['license']}', it must be Apache-2.0"))


def check_description(fields, findings):
    """Rule G2.2: at most 1024 characters, names the method, names four kinds, says what it is not for."""
    description = fields.get("description", "")
    if len(description) > 1024:
        findings.append(("G2.2", None,
                         f"description is {len(description)} characters, the limit is 1024"))
    if "Initiate Helix Protocol" not in description:
        findings.append(("G2.2", None, "description does not contain 'Initiate Helix Protocol'"))
    named = [kind for kind in KINDS if re.search(r"\b" + kind + r"\b", description)]
    if len(named) < 4:
        findings.append(("G2.2", None,
                         f"description names {len(named)} kinds, it needs at least four"))
    if "not for small fixes" not in description.lower():
        findings.append(("G2.2", None, "description does not say 'not for small fixes'"))


def check_length(lines, findings):
    """Rule G2.3: the file has fewer than 500 lines."""
    count = len(lines) - 1
    if count >= 500:
        findings.append(("G2.3", None, f"SKILL.md has {count} lines, it must be under 500"))


def check_sections(lines, findings):
    """Rule G2.4: the level-2 headings are the plan's list, in order."""
    names = [line[3:].strip(BLANKS) for line in lines if line.startswith("## ")]
    if names != H2_ORDER:
        findings.append(("G2.4", None,
                         f"level-2 sections are {names}, they must be {H2_ORDER} in that order"))


def check_links(folder, lines, findings):
    """Rule G2.5: relative links point to files inside the folder, and the chapters are linked."""
    base = os.path.abspath(folder)
    relative = []
    for number, line in enumerate(lines, start=1):
        for target in LINK_RE.findall(line):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            rel = target.split("#", 1)[0]
            relative.append(rel)
            path = os.path.abspath(os.path.join(base, rel))
            if not path.startswith(base + os.sep):
                findings.append(("G2.5", number, f"{target} leaves the skill folder"))
            else:
                kind = kind_or_unread(path)
                if kind is not None and kind != "file":
                    findings.append(("G2.5", number, f"{target} does not exist"))
    if not relative:
        findings.append(("G2.5", None, "no relative links found"))
    for chapter in CHAPTERS:
        if chapter not in relative:
            findings.append(("G2.5", None, f"{chapter} is not linked from SKILL.md"))
        kind = kind_or_unread(os.path.join(base, chapter))
        if kind is not None and kind != "file":
            findings.append(("G2.5", None, f"{chapter} does not exist"))


def reason_of(error):
    return getattr(error, "strerror", None) or str(error)


FILE_TYPE, FOLDER_TYPE, REGULAR_TYPE = 0o170000, 0o040000, 0o100000  # st_mode's type bits, as in stat.h


def place_kind(path):
    """What is at a path: "file", "folder", "other" or "absent", read by stat (G10.60). Any other OSError is
    raised: exists, isdir and isfile answer False on such an error, and a place not read is never absent."""
    try:
        mode = os.stat(path).st_mode
    except (FileNotFoundError, NotADirectoryError, ValueError):
        return "absent"
    if mode & FILE_TYPE == REGULAR_TYPE:
        return "file"
    if mode & FILE_TYPE == FOLDER_TYPE:
        return "folder"
    return "other"


def not_read(path, error):
    """Name a place that could not be read, once, and list it in UNREAD: the exit is then 2 (G10.60)."""
    if path not in UNREAD:
        cannot_read(path, reason_of(error))
        UNREAD.append(path)


def kind_or_unread(path):
    """place_kind, with a place not read named (not_read) and answered as None."""
    try:
        return place_kind(path)
    except OSError as error:
        not_read(path, error)
        return None


def read_text(path):
    """The text of a file, or None when it cannot be read. Such a file is named and listed in UNREAD."""
    try:
        text, offset = read_person(path)
    except OSError as error:
        not_read(path, error)
        return None
    if offset is not None:
        not_utf8(path, offset)
        UNREAD.append(path)
        return None
    return text


def not_judged(rule, path):
    """Say, on standard error, that a check is not judged because a file it reads was not read."""
    say("{}: not judged, because {} could not be read".format(rule, shlex.quote(path)), err=True)


def check_byte_order(text, findings):
    """Rule G10.21: a file that starts with U+FEFF has no frontmatter a reader finds. Named first."""
    if text.startswith("\ufeff"):
        findings.append(("G10.21", None,
                         "SKILL.md starts with U+FEFF, so skill_check finds no frontmatter in it"))


def check_frontmatter_chars(text, lines, findings):
    """Rule G10.21: NEL, U+2028, U+2029 and a lone CR in the frontmatter, found before the text is cut into lines."""
    if not lines or lines[0].strip(BLANKS) != "---":
        return
    closing = next((n for n in range(1, len(lines)) if lines[n].strip(BLANKS) == "---"), len(lines))
    ends = [match.end() for match in LINE_END_RE.finditer(text)]
    starts = [0] + ends
    first = starts[1] if len(lines) > 1 else len(text)
    last = starts[closing] if closing < len(lines) else len(text)
    found = {}
    for index in range(first, last):
        char = text[index]
        if char in "\x85\u2028\u2029":
            code = ord(char)
        elif char == "\r" and (index + 1 >= len(text) or text[index + 1] != "\n"):
            code = 0x0D
        else:
            continue
        line = 1 + sum(1 for end in ends if end <= index)
        if code in found:
            found[code][1] += 1
        else:
            found[code] = [line, 1]
    for code in FRONTMATTER_KINDS:
        if code in found:
            line, count = found[code]
            findings.append(("G10.21", line,
                             "SKILL.md's frontmatter holds U+%04X (%d %s), which YAML readers do not read alike"
                             % (code, count, "time" if count == 1 else "times")))


def listing(folder, unjudged):
    """The sorted names in a folder. A folder that cannot be listed is named, listed in UNREAD and unjudged."""
    try:
        return sorted(os.listdir(folder))
    except OSError as error:
        cannot_read(folder, reason_of(error))
        UNREAD.append(folder)
        unjudged.append(folder)
        return []


def by_hand_text(folder, unjudged):
    """The text of every '## By hand' section in the chapters of references/. Unread chapters go to unjudged."""
    refs = os.path.join(folder, "references")
    kind = kind_or_unread(refs)
    if kind is None:
        unjudged.append(refs)
        return ""
    if kind != "folder":
        return ""
    parts = []
    for name in listing(refs, unjudged):
        if not name.endswith(".md"):
            continue
        path = os.path.join(refs, name)
        text = read_text(path)
        if text is None:
            unjudged.append(path)
            continue
        section = []
        inside = False
        for line in person_lines(text):
            if line.startswith("## "):
                inside = line.rstrip(BLANKS) == "## By hand"
            if inside:
                section.append(line)
        parts.append("\n".join(section))
    return "\n".join(parts)


def check_by_hand(folder, findings):
    """Rule INV4: every rule ID a script lists in its CHECKS tuple has a by-hand step.

    When a chapter or a script cannot be read, no step is judged absent: one line says so instead.
    """
    scripts = os.path.join(folder, "scripts")
    kind = kind_or_unread(scripts)
    if kind is None:
        not_judged("INV4", scripts)
        return
    if kind != "folder":
        return
    unjudged = []
    by_hand = by_hand_text(folder, unjudged)
    checks = []
    for name in listing(scripts, unjudged):
        if not name.endswith(".py"):
            continue
        path = os.path.join(scripts, name)
        text = read_text(path)
        if text is None:
            unjudged.append(path)
            continue
        match = CHECKS_RE.search("\n".join(person_lines(text)))
        if match is None:
            findings.append(("INV4", None, f"{name} has no CHECKS tuple"))
            continue
        checks.append((name, QUOTED_RE.findall(match.group(1))))
    if unjudged:
        not_judged("INV4", unjudged[0])
        return
    for name, check_ids in checks:
        for check_id in check_ids:
            pattern = r"(?<![A-Za-z0-9_])" + re.escape(check_id) + r"(?![A-Za-z0-9_])"
            if not re.search(pattern, by_hand):
                findings.append(("INV4", None,
                                 f"{check_id} from {name} has no step in a By hand section"))


def check_skill(folder):
    """All findings for the skill folder."""
    findings = []
    path = os.path.join(folder, "SKILL.md")
    kind = kind_or_unread(path)
    if kind is None:
        not_judged("G2", path)
    elif kind != "file":
        findings.append(("G2.1", None, "SKILL.md is missing from the skill folder"))
    else:
        text = read_text(path)
        if text is None:
            not_judged("G2", path)
        else:
            lines = person_lines(text)
            check_byte_order(text, findings)
            fields = frontmatter(lines)
            check_name_and_place(folder, fields, findings)
            check_description(fields, findings)
            check_length(lines, findings)
            check_sections(lines, findings)
            check_links(folder, lines, findings)
            check_frontmatter_chars(text, lines, findings)
    check_by_hand(folder, findings)
    return findings



def main(argv=None):
    keep_streams()  # R54: before any line
    # UTF-8 on every system: a pipe on Windows is otherwise the code page (G10.43). backslashreplace never raises.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = Parser(
        description="Check a skill folder against rules G2.1 to G2.5 and INV4. Reads files only."
    )
    parser.add_argument("skill_dir", metavar="SKILL_DIR",
                        help="the skill folder, such as skills/windstorm-helix-protocol")
    args = parser.parse_args(argv)

    try:
        folder_kind = place_kind(args.skill_dir)
    except OSError as error:
        cannot_read(args.skill_dir, reason_of(error))
        return 2
    if folder_kind != "folder":
        say(f"skill_check: not a folder: {args.skill_dir}", err=True)
        say("Next: name a folder that exists.", err=True)
        return 2
    findings = check_skill(args.skill_dir)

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
