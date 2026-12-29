#!/usr/bin/env python3
"""Check Markdown files for wording the method must not use (rule INV1).

Usage:
  wording_check.py PATH [PATH ...]

A PATH is a Markdown file, which is read as named, or a folder, which is
searched for .md files. Folders skip .git and tests/fixtures/wording. Text in
code spans and fenced code blocks is quoted, not claimed, so it is not read.
Each finding is one line: "INV1 line N: FILE: PATTERN", where PATTERN is the
banned phrase. A file or folder that cannot be read is never a pass: it is
named on stderr as "wording_check: cannot read PATH: REASON". Exit codes: 0 no
findings, 1 findings, 2 usage or read error (2 wins over 1). This script only
reads files.
"""

import os
import sys

FLOOR = (3, 9)
if sys.version_info < FLOOR:
    if sys.stderr is not None:
        try:
            print("wording_check: needs Python 3.9 or newer; this is {}.{}.{}".format(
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

CHECKS = ("INV1",)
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
    say("wording_check: cannot read {}: {}".format(path, reason), err=True)
    say("Next: check that " + shlex.quote(path) + " exists and this account can read it, then run the check again.",
        err=True)

PHRASES = (
    "the first to",
    "first ever",
    "identical to",
    "the same algorithm",
    "a law of",
    "law of nature",
    "the ribosome reads the DNA",
)
PHRASE_RES = [
    (phrase, re.compile(
        r"(?<![A-Za-z0-9_])"
        + r"\s+".join(re.escape(part) for part in phrase.split(" "))
        + r"(?![A-Za-z0-9_])",
        re.IGNORECASE))
    for phrase in PHRASES
]
CODE_SPAN_RE = re.compile(r"`[^`]*`")
SKIP_NAME = ".git"
SKIP_TAIL = os.path.join("tests", "fixtures", "wording")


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


def hits_in_lines(lines):
    """(line number, phrase) for each banned phrase found in prose."""
    hits = []
    for number, line in enumerate(mask_fences(lines), start=1):
        prose = CODE_SPAN_RE.sub(lambda match: " " * len(match.group(0)), line)
        for phrase, pattern in PHRASE_RES:
            for _ in pattern.finditer(prose):
                hits.append((number, phrase))
    return hits


def skipped(path):
    """True for a folder the search never enters."""
    if os.path.basename(os.path.normpath(path)) == SKIP_NAME:
        return True
    return os.path.abspath(path).endswith(os.sep + SKIP_TAIL)


def markdown_files(paths, unreadable):
    """Each named file, then every .md file under each named folder.

    A folder that cannot be listed is added to unreadable as (path, reason).
    """
    def on_error(error):
        unreadable.append((error.filename, reason_of(error)))

    found = []
    for path in paths:
        if not os.path.isdir(path):
            found.append(path)
            continue
        if skipped(path):
            continue
        for folder, dirs, files in os.walk(path, onerror=on_error):
            dirs[:] = sorted(d for d in dirs if not skipped(os.path.join(folder, d)))
            for name in sorted(files):
                if name.endswith(".md"):
                    found.append(os.path.join(folder, name))
    return found


def reason_of(error):
    """The plain reason for a read error, such as 'Permission denied'."""
    return getattr(error, "strerror", None) or str(error)



def main(argv=None):
    keep_streams()  # R54: before any line
    # UTF-8 on every system: a pipe on Windows is otherwise the code page (G10.43). backslashreplace never raises.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = Parser(
        description="Check Markdown files for banned wording (INV1). Reads files only."
    )
    parser.add_argument("paths", nargs="+", metavar="PATH",
                        help="a Markdown file, or a folder to search for .md files")
    args = parser.parse_args(argv)

    findings = []
    unreadable = []
    not_read = False
    for path in markdown_files(args.paths, unreadable):
        try:
            text, offset = read_person(path)
        except OSError as error:
            unreadable.append((path, reason_of(error)))
            continue
        if offset is not None:
            not_utf8(path, offset)
            not_read = True
            continue
        for number, phrase in hits_in_lines(person_lines(text)):
            findings.append(f"INV1 line {number}: {path}: {phrase}")

    for finding in findings:
        say(finding)
    for path, reason in unreadable:
        cannot_read(path, reason)
    if unreadable or not_read:
        return 2
    return 1 if findings else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        flush_streams()
