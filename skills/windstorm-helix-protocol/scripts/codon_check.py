#!/usr/bin/env python3
"""Check a DNA strand plan: version line, genes, codons, invariants and proofs.

Usage:
  codon_check.py PLAN.md [--proofs DIR ...] [--lint [--strict]]

Each finding is one line: "RULE line N: message", or "RULE: message" when no
line applies. Exit codes: 0 no findings, 1 findings, 2 usage or read error.
With --lint, warnings are "lint line N: message". They change the exit code
only with --strict. With --proofs, an open codon (title ends with " (open)")
gets an "open line N: ..." note instead of a G8.2 finding when its proof is
missing, and a note when its proof exists. Notes never change the exit code.
With --proofs and --lint, a live item proven only by an eval case folder (no
test named for it, no docs/PROOFS.md line) gets a "lint line N" warning (G8.10).
A file or folder that cannot be read is never a pass: it is named on stderr
as "codon_check: cannot read PATH: REASON", the other files are still read,
and the exit is 2 (G8.11). Nothing is judged absent from a file that was not
read: such a check says "not judged, because PATH could not be read" on stderr
(G10.21). The plan is the one input that stops the run. This script only reads
files.
"""

import os
import sys

FLOOR = (3, 9)
if sys.version_info < FLOOR:
    if sys.stderr is not None:
        try:
            print("codon_check: needs Python 3.9 or newer; this is {}.{}.{}".format(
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

HEADING_RE = re.compile(r"^(#{1,6}) (\S.*?)\s*$")
GENE_HEADING_RE = re.compile(r"^### G(\d+) \S")
VERSION_RE = re.compile(
    r"^\*\*Plan version (\d+)\.(\d+) .*?"
    r"(\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01]))"
)
CODON_START_RE = re.compile(r"\*\*G\d+\.\d+ ")
CODON_RE = re.compile(r"\*\*G(\d+)\.(\d+) ([^*]+?)\.\*\*")
REMOVED_RE = re.compile(r"\*\*G(\d+)\.(\d+) Removed in plan \d+\.\d+:\*\* \S")
INVARIANT_RE = re.compile(r"\*\*INV(\d+) [^*]+?\.\*\*")
PROOF_NAME_RE = re.compile(r"(test_\w+|evals/cases/[^\s`]+|by hand)")
NEEDS_RE = re.compile(r"Needs:(.*?)\.(?=\s|$)", re.S)
ITEM_RE = re.compile(r"^\s*\d+\.\s")
CHANGELOG_RE = re.compile(r"^## Plan (\d+)\.(\d+)(?!\d)")
MENTION_RE = re.compile(
    r"(?<![A-Za-z0-9_])(G(\d+)(?:\.(\d+))?|INV(\d+))(?![A-Za-z0-9_])"
)
CODE_SPAN_RE = re.compile(r"`[^`]*`")
PROOF_LINE_RE = re.compile(
    r"^(\S+) (\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])) (\S.*?) (\S+)$"
)
DEF_TEST_RE = re.compile(r"^\s*def (test_\w+)\s*\(", re.M)
VAGUE_WORDS = (
    "should", "appropriate", "as needed", "etc.", "robust", "user-friendly",
    "fast", "simple", "easy", "properly", "reasonable", "various", "nice", "clean",
)
VAGUE_PATTERNS = [
    re.compile(r"(?<![A-Za-z0-9])" + r"\s+".join(re.escape(part) for part in word.split(" "))
               + r"(?![A-Za-z0-9])", re.IGNORECASE)
    for word in VAGUE_WORDS
]
WORD_CAP = 80

CHECKS = (
    "G1.1", "G1.2", "G1.3", "G1.4", "G1.5", "G1.6", "G1.7", "G1.8", "G1.9",
    "G1.10", "G1.11", "G8.2", "G8.3", "G8.9", "G8.10",
)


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
    """Name a file that is not UTF-8 text, and the one next step, on standard error (G10.21, G10.23)."""
    say("{} is not UTF-8 text (its first bad byte is at offset {}){}".format(path, offset, tail), err=True)
    say("Next: save " + shlex.quote(path) + " as UTF-8 text, then run the check again.", err=True)


def cannot_read(path, reason):
    """Name a file that cannot be read, and the one next step, on standard error (G10.23)."""
    say("codon_check: cannot read {}: {}".format(path, reason), err=True)
    say("Next: check that " + shlex.quote(path) + " exists and this account can read it, then run the check again.",
        err=True)


NAMED = set()
UNREAD = []     # every file or folder that was not read: the exit is 2
UNJUDGED = []  # proof sources (test files, PROOFS.md, eval listings) not read whole: no absence is judged
NOTED = []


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


def not_judged(rule, path):
    """Say, on standard error, that a check is not judged because a file it reads was not read."""
    say("{}: not judged, because {} could not be read".format(rule, shlex.quote(path)), err=True)


def proof_source_failed(path, error=None, offset=None):
    """A proof source that was not read whole: named once, listed in UNREAD and UNJUDGED."""
    if path in NAMED:
        return
    NAMED.add(path)
    if error is not None:
        cannot_read(path, reason_of(error))
    else:
        not_utf8(path, offset, "; its names were read around the bad bytes")
    UNREAD.append(path)
    UNJUDGED.append(path)


def mask_fences(lines):
    """Blank out fenced code blocks, keeping line numbers."""
    masked = []
    fenced = False
    for line in lines:
        if line.lstrip(" ").startswith("```"):
            fenced = not fenced
            masked.append("")
        elif fenced:
            masked.append("")
        else:
            masked.append(line)
    return masked


def proof_tokens(text):
    """Every test name, eval folder or 'by hand' that follows a 'Proof:' in the text."""
    tokens = []
    for match in re.finditer(r"Proof:", text):
        tokens.extend(PROOF_NAME_RE.findall(text[match.end():]))
    return tokens


def parse(lines):
    """Split lines into headings and paragraphs (blocks of non-blank lines)."""
    headings = []
    paragraphs = []
    block = []

    def flush():
        if block:
            paragraphs.append({
                "line": block[0][0],
                "text": "\n".join(text for _, text in block),
                "heading": len(headings) - 1 if headings else None,
            })
            block.clear()

    for number, line in enumerate(lines, start=1):
        match = HEADING_RE.match(line)
        if match:
            flush()
            gene = GENE_HEADING_RE.match(line)
            headings.append({
                "line": number,
                "level": len(match.group(1)),
                "text": match.group(2),
                "gene": int(gene.group(1)) if gene else None,
            })
        elif not line.strip(BLANKS):
            flush()
        else:
            block.append((number, line))
    flush()
    return headings, paragraphs


def section_bounds(headings, index, total):
    """First and last line of a heading's section (up to the next same-or-higher heading)."""
    level = headings[index]["level"]
    end = total
    for later in headings[index + 1:]:
        if later["level"] <= level:
            end = later["line"] - 1
            break
    return headings[index]["line"], end


def inside(rel):
    """True when a relative path stays inside the repository folder."""
    return not os.path.isabs(rel) and os.path.normpath(rel).split(os.sep)[0] != os.pardir


def check_plan(lines, plan_path):
    """Run rules G1.1 to G1.11 on the plan lines. Returns findings and the parsed items."""
    findings = []

    def add(rule, line, message):
        findings.append((rule, line, message))

    masked = mask_fences(lines)
    headings, paragraphs = parse(masked)
    total = len(masked)

    # G1.1 Version line.
    version = None
    version_line = None
    for number, line in enumerate(masked, start=1):
        if line.startswith("**Plan version "):
            version_line = number
            match = VERSION_RE.match(line)
            if match:
                version = (int(match.group(1)), int(match.group(2)))
            else:
                add("G1.1", number, "version line has no X.Y version and YYYY-MM-DD date")
            break
    if version_line is None:
        add("G1.1", None, "no line starts with '**Plan version '")

    # G1.2 Gene headings.
    gene_lines = {}
    for index, heading in enumerate(headings):
        if heading["gene"] is None:
            continue
        number = heading["gene"]
        parent = None
        for earlier in reversed(headings[:index]):
            if earlier["level"] < 3:
                parent = earlier["text"]
                break
        if parent is None or "Genes" not in parent:
            add("G1.2", heading["line"],
                f"gene G{number} is not under a heading that contains 'Genes'")
        if number in gene_lines:
            add("G1.2", heading["line"],
                f"gene G{number} repeats the number from line {gene_lines[number]}")
        else:
            gene_lines[number] = heading["line"]

    # G1.3 Codon paragraphs; codons collected for later rules.
    codons = []
    invariants = []
    for para in paragraphs:
        text = para["text"]
        line = para["line"]
        if CODON_START_RE.match(text):
            removed = REMOVED_RE.match(text)
            normal = CODON_RE.match(text)
            pattern = removed or normal
            if pattern is None:
                add("G1.3", line, "paragraph starts like a codon but has the wrong form")
                continue
            gene, num = int(pattern.group(1)), int(pattern.group(2))
            title = normal.group(3) if normal else ""
            codons.append({"line": line, "gene": gene, "num": num,
                           "removed": removed is not None, "text": text,
                           "open": title.endswith(" (open)")})
            owner = headings[para["heading"]]["gene"] if para["heading"] is not None else None
            if owner != gene:
                add("G1.3", line, f"codon G{gene}.{num} is not under the heading of gene G{gene}")
        else:
            inv = INVARIANT_RE.match(text)
            if inv:
                invariants.append({"line": line, "num": int(inv.group(1)), "text": text})

    # G1.4 Every live codon has a proof; G1.5 every invariant has Proof:.
    for codon in codons:
        if not codon["removed"] and not proof_tokens(codon["text"]):
            add("G1.4", codon["line"],
                f"codon G{codon['gene']}.{codon['num']} has no proof "
                "(test name, eval folder or 'by hand')")
    for inv in invariants:
        if "Proof:" not in inv["text"]:
            add("G1.5", inv["line"], f"invariant INV{inv['num']} has no Proof:")

    # G1.6 Numbering runs 1, 2, 3 with no gaps or repeats.
    by_gene = {}
    for codon in codons:
        by_gene.setdefault(codon["gene"], []).append(codon)
    for gene, items in by_gene.items():
        for position, item in enumerate(items, start=1):
            if item["num"] != position:
                add("G1.6", item["line"],
                    f"codon numbers in gene G{gene} do not run 1, 2, 3 with no gaps or repeats")
                break
    for position, inv in enumerate(invariants, start=1):
        if inv["num"] != position:
            add("G1.6", inv["line"],
                "invariant numbers do not run 1, 2, 3 with no gaps or repeats")
            break

    codon_ids = {(c["gene"], c["num"]) for c in codons}
    invariant_ids = {inv["num"] for inv in invariants}

    # G1.7 Every gene, codon or invariant named in prose exists.
    for number, line in enumerate(masked, start=1):
        prose = CODE_SPAN_RE.sub(" ", line)
        for match in MENTION_RE.finditer(prose):
            if match.group(4) is not None:
                exists = int(match.group(4)) in invariant_ids
            elif match.group(3) is not None:
                exists = (int(match.group(2)), int(match.group(3))) in codon_ids
            else:
                exists = int(match.group(2)) in gene_lines
            if not exists:
                add("G1.7", number, f"{match.group(1)} is named but not in the plan")

    # G1.8 Needs: names existing codons, and the chain has no loop.
    graph = {}
    node_line = {}
    for codon in codons:
        match = NEEDS_RE.search(CODE_SPAN_RE.sub(" ", codon["text"]))
        if not match:
            continue
        key = (codon["gene"], codon["num"])
        node_line[key] = codon["line"]
        targets = [(int(g), int(m)) for g, m in re.findall(r"G(\d+)\.(\d+)", match.group(1))]
        if not targets:
            add("G1.8", codon["line"], f"Needs: in G{key[0]}.{key[1]} names no codon")
        for target in targets:
            if target not in codon_ids:
                add("G1.8", codon["line"],
                    f"Needs: names G{target[0]}.{target[1]}, which is not in the plan")
        graph[key] = targets

    state = {}

    def visit(node):
        state[node] = "open"
        for target in graph.get(node, []):
            if state.get(target) == "open":
                add("G1.8", node_line.get(node),
                    f"G{node[0]}.{node[1]} needs a chain that loops back to "
                    f"G{target[0]}.{target[1]}")
            elif target not in state:
                visit(target)
        state[node] = "done"

    for node in graph:
        if node not in state:
            visit(node)

    # G1.9 Every gene is named in a Milestones or Open questions section.
    scheduled_lines = []
    for index, heading in enumerate(headings):
        if "Milestones" in heading["text"] or "Open questions" in heading["text"]:
            start, end = section_bounds(headings, index, total)
            scheduled_lines.extend(masked[start - 1:end])
    scheduled = "\n".join(scheduled_lines)
    for number in sorted(gene_lines):
        if not re.search(r"(?<![A-Za-z0-9_])G%d(?:\.\d+)?(?![A-Za-z0-9_])" % number, scheduled):
            add("G1.9", gene_lines[number],
                f"gene G{number} is not in a Milestones or Open questions section")

    # G1.10 Every numbered open question carries ASSUMES:.
    for index, heading in enumerate(headings):
        if "Open questions" not in heading["text"]:
            continue
        start, end = section_bounds(headings, index, total)
        items = []
        current = None
        for number in range(start + 1, end + 1):
            line = masked[number - 1]
            if HEADING_RE.match(line):
                current = None
                continue
            if ITEM_RE.match(line):
                current = (number, [])
                items.append(current)
            if current is not None:
                current[1].append(line)
        for number, body in items:
            if "ASSUMES:" not in "\n".join(body):
                add("G1.10", number, "open question has no ASSUMES:")

    # G1.11 The newest changelog entry matches the plan version.
    if version is not None:
        changelog = os.path.join(os.path.dirname(os.path.abspath(plan_path)), "CHANGELOG.md")
        try:
            changelog_kind = place_kind(changelog)
        except OSError as error:
            changelog_kind = None
            cannot_read(changelog, reason_of(error))
            UNREAD.append(changelog)
            not_judged("G1.11", changelog)
        if changelog_kind == "file":
            log_text = None
            try:
                log_text, offset = read_person(changelog)
            except OSError as error:
                cannot_read(changelog, reason_of(error))
                UNREAD.append(changelog)
            else:
                if offset is not None:
                    not_utf8(changelog, offset)
                    UNREAD.append(changelog)
            if log_text is None:
                not_judged("G1.11", changelog)
            else:
                newest = None
                for number, line in enumerate(person_lines(log_text), start=1):
                    match = CHANGELOG_RE.match(line)
                    if match:
                        newest = (int(match.group(1)), int(match.group(2)), number)
                        break
                if newest is None:
                    add("G1.11", None, "CHANGELOG.md has no '## Plan X.Y' heading")
                elif newest[:2] != version:
                    add("G1.11", newest[2],
                        f"newest changelog entry is Plan {newest[0]}.{newest[1]}, "
                        f"but the plan is {version[0]}.{version[1]}")

    return {"findings": findings, "codons": codons, "invariants": invariants}


class Unreadable(Exception):
    """A file or folder the check was asked to read could not be read."""

    def __init__(self, path, error):
        super().__init__(path)
        self.path = path
        self.reason = getattr(error, "strerror", None) or str(error)


def test_names_in(folder):
    """Every test_ function name defined in a .py file under the folder.

    Folders named .git or fixtures are not searched below the given folder.
    The given folder itself is always read, whatever its name. A folder or
    test file that cannot be read is named and makes absences unjudged (G8.2).
    """
    def on_error(error):
        proof_source_failed(error.filename or folder, error=error)

    names = set()
    for root, dirs, files in os.walk(folder, onerror=on_error):
        dirs[:] = [d for d in dirs if d not in (".git", "fixtures")]
        for name in files:
            if name.endswith(".py"):
                path = os.path.join(root, name)
                try:
                    text, offset = read_person(path, replace=True)
                except OSError as error:
                    proof_source_failed(path, error=error)
                    continue
                if offset is not None:
                    proof_source_failed(path, offset=offset)
                names.update(DEF_TEST_RE.findall(text))
    return names


def is_kind(path, kind):
    """Whether a proof source is there as that kind. One not read is named and leaves the proofs unjudged (G10.60)."""
    try:
        return place_kind(path) == kind
    except OSError as error:
        proof_source_failed(path, error=error)
        return False


def proof_line_found(folder, item_id):
    """True when docs/PROOFS.md has a valid line for the item with evidence present."""
    path = os.path.join(folder, "docs", "PROOFS.md")
    try:
        if place_kind(path) != "file":
            return False
    except OSError as error:
        proof_source_failed(path, error=error)
        return False
    try:
        text, offset = read_person(path, replace=True)
    except OSError as error:
        proof_source_failed(path, error=error)
        return False
    if offset is not None:
        proof_source_failed(path, offset=offset)
    for raw in person_lines(text):
        match = PROOF_LINE_RE.match(raw.strip(BLANKS))
        if not match or match.group(1) != item_id:
            continue
        evidence = match.group(4)
        if inside(evidence) and is_kind(os.path.join(folder, evidence), "file"):
            return True
    return False


def test_base(item_id):
    """The name a test function must start with to be named for a codon or invariant."""
    if item_id.startswith("INV"):
        return "test_" + item_id
    gene, num = item_id[1:].split(".")
    return f"test_G{gene}_{num}"


def named_for(item_id, name):
    """True when a test name is the codon's or invariant's, not one that only starts alike."""
    base = test_base(item_id)
    return name == base or name.startswith(base + "_")


def eval_named_for(item_id, folder):
    """True when evals/cases/ holds a folder named g<n>-<m>-<what> for the codon."""
    if item_id.startswith("INV"):
        return False
    gene, num = item_id[1:].split(".")
    prefix = f"g{gene}-{num}-"
    cases = os.path.join(folder, "evals", "cases")
    if not is_kind(cases, "folder"):
        return False
    try:
        names = os.listdir(cases)
    except OSError as error:
        proof_source_failed(cases, error=error)
        return False
    return any(
        name.startswith(prefix) and len(name) > len(prefix)
        and is_kind(os.path.join(cases, name), "folder")
        for name in names
    )


def clause_eval_found(text, folder):
    """True when a folder named in the Proof clause exists under the folder."""
    for token in proof_tokens(text):
        if token.startswith("evals/cases/"):
            rel = token.rstrip("/.,;:")
            if inside(rel) and is_kind(os.path.join(folder, rel), "folder"):
                return True
    return False


def checked_items(model):
    """Each live codon and each invariant, with its ID such as 'G1.2' or 'INV1'."""
    checked = [(f"G{c['gene']}.{c['num']}", c) for c in model["codons"] if not c["removed"]]
    checked += [(f"INV{inv['num']}", inv) for inv in model["invariants"]]
    return checked


def proof_results(model, folders):
    """Each live codon and invariant with whether its proof is found: True, False, or None (not judged)."""
    test_names = set()
    for folder in folders:
        test_names |= test_names_in(folder)
    results = []
    for item_id, item in checked_items(model):
        found = any(named_for(item_id, name) for name in test_names)
        if not found:
            found = any(
                eval_named_for(item_id, folder)
                or clause_eval_found(item["text"], folder)
                or proof_line_found(folder, item_id)
                for folder in folders
            )
            if not found and UNJUDGED:
                found = None
                if not NOTED:
                    NOTED.append(True)
                    not_judged("G8.2", UNJUDGED[0])
        results.append((item_id, item, found))
    return results


def proof_findings(model, folders):
    """Rule G8.2: every live codon and invariant needs a proof, except open codons (G8.9)."""
    findings = []
    for item_id, item, found in proof_results(model, folders):
        if found is None:
            continue
        if not found and not item.get("open"):
            findings.append(("G8.2", item["line"], f"{item_id} has no proof found"))
    return findings


def open_notes(model, folders):
    """Rule G8.9: notes for open codons, planned or already proven. Never findings."""
    notes = []
    for item_id, item, found in proof_results(model, folders):
        if not item.get("open") or found is None:
            continue
        if found:
            notes.append(("open", item["line"], f"{item_id} is marked open but its proof exists"))
        else:
            notes.append(("open", item["line"], f"{item_id} is planned, no proof yet"))
    return notes


def eval_only_warnings(model, folders):
    """Rule G8.10: live items whose only proof is an eval case folder. Open codons are skipped."""
    test_names = set()
    for folder in folders:
        test_names |= test_names_in(folder)
    warnings = []
    for item_id, item in checked_items(model):
        if item.get("open") or UNJUDGED:
            continue
        if any(named_for(item_id, name) for name in test_names):
            continue
        if any(proof_line_found(folder, item_id) for folder in folders):
            continue
        if any(eval_named_for(item_id, folder) or clause_eval_found(item["text"], folder)
               for folder in folders):
            warnings.append(("lint", item["line"],
                             f"{item_id} is proven only by an eval folder; "
                             "add a test that pins what it measured"))
    return warnings


def lint_findings(model):
    """Warnings for vague words and for codons over the word cap (codon paragraphs only)."""
    findings = []
    for codon in model["codons"]:
        # Code spans are examples, not prose: blank them, keeping line breaks (G8.3).
        text = CODE_SPAN_RE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), codon["text"])
        label = f"G{codon['gene']}.{codon['num']}"
        for pattern in VAGUE_PATTERNS:
            for match in pattern.finditer(text):
                line = codon["line"] + text.count("\n", 0, match.start())
                phrase = re.sub(r"[ \t\n]+", " ", match.group(0))
                findings.append(("lint", line, f"vague word '{phrase}' in codon {label}"))
        words = len(re.findall(r"[^ \t\n]+", text))
        if words > WORD_CAP:
            findings.append(("lint", codon["line"],
                             f"codon {label} has {words} words, over the cap of {WORD_CAP}"))
    return sorted(findings, key=lambda finding: finding[1])


def main(argv=None):
    keep_streams()  # R54: before any line
    # UTF-8 on every system: a pipe on Windows is otherwise the code page (G10.43). backslashreplace never raises.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = Parser(
        description="Check a strand plan and, with --proofs, its proofs. Reads files only."
    )
    parser.add_argument("plan", help="path to the strand plan (PLAN.md)")
    parser.add_argument("--proofs", action="append", default=[], metavar="DIR",
                        help="repository folder to search for proofs (repeatable)")
    parser.add_argument("--lint", action="store_true",
                        help="warn on vague words and codons over the word cap")
    parser.add_argument("--strict", action="store_true",
                        help="with --lint, lint warnings change the exit code")
    args = parser.parse_args(argv)

    for folder in args.proofs:
        try:
            folder_kind = place_kind(folder)
        except OSError as error:
            cannot_read(folder, reason_of(error))
            return 2
        if folder_kind != "folder":
            say(f"codon_check: not a folder: {folder}", err=True)
            say("Next: name a folder that exists.", err=True)
            return 2

    try:
        try:
            text, offset = read_person(args.plan)
        except OSError as error:
            raise Unreadable(args.plan, error)
        if offset is not None:
            not_utf8(args.plan, offset)
            return 2
        model = check_plan(person_lines(text), args.plan)
        findings = list(model["findings"])
        notes = []
        if args.proofs:
            findings.extend(proof_findings(model, args.proofs))
            notes = open_notes(model, args.proofs)
        warnings = []
        if args.lint:
            warnings = lint_findings(model)
            if args.proofs:
                warnings = sorted(warnings + eval_only_warnings(model, args.proofs),
                                  key=lambda finding: finding[1])
    except Unreadable as problem:
        cannot_read(problem.path, problem.reason)
        return 2

    for rule, line, message in findings:
        if line is not None:
            say(f"{rule} line {line}: {message}")
        else:
            say(f"{rule}: {message}")
    for rule, line, message in notes:
        say(f"{rule} line {line}: {message}")
    for rule, line, message in warnings:
        say(f"{rule} line {line}: {message}")
    if UNREAD:
        return 2
    if args.strict:
        return 1 if findings or warnings else 0
    return 1 if findings else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        flush_streams()
