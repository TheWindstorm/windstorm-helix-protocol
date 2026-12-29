#!/usr/bin/env python3
"""Print this copy's version, then whether its catalog lists a newer one (rule G10.37).

Usage:
  version.py

The first line is the skill's version line, as the skill's first message gives it, with the version read from this
copy's own SKILL.md, never from its folder's name. The second line says one of these, for this copy:
  the newest released (X), read from its catalog at TIME; that copy was last updated WHEN
  newer released: Y (you have X), read from its catalog at TIME; that copy was last updated WHEN
  the catalog's copy, read at TIME, lists X, older than this copy (Y): not known
  the catalog could not be read at TIME: not known
  the catalog's copy lists X, read at TIME; when that copy was last updated is not recorded: not known
  installed without a catalog: no release check
  not released: no release check (a copy whose version is 0.0.0)
The catalog is the local copy Claude Code keeps of the catalog this copy was installed from, as a plugin; its entry
for this plugin names the version Claude Code would update to. TIME and WHEN are in this computer's local time, with
its zone. The script fetches nothing and changes nothing: no update, no catalog refresh. Exit codes: 0 the two lines
were printed, 2 usage error or this copy's SKILL.md could not be read. This script only reads files.
"""

import os
import sys

FLOOR = (3, 9)
if sys.version_info < FLOOR:
    if sys.stderr is not None:
        try:
            print("version: needs Python 3.9 or newer; this is {}.{}.{}".format(
                *sys.version_info[:3]), file=sys.stderr)
            print("Next: run it with Python 3.9 or newer.", file=sys.stderr)
            sys.stderr.flush()
        except OSError as error:  # R54: only a reader that has stopped (EPIPE, or EINVAL as Windows gives it)
            if not isinstance(error, BrokenPipeError) and error.errno != 22:
                raise
            os.dup2(os.open(os.devnull, os.O_WRONLY), 2)
    sys.exit(2)

import argparse
import datetime
import json
import re
import unicodedata

CHECKS = ()
BLANKS = " \t"  # the only blanks in Markdown and YAML (G10.21): a space and a TAB
SHOWN = ("Cc", "Cf", "Cs", "Zl", "Zp")
NOTE = " (shown changed: it held a character that is not printed as it is)"
BACKSLASH = chr(92)

SKILL_NAME = "windstorm-helix-protocol"
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION_RE = re.compile(r'^[ \t]+version:[ \t]*"(\d+\.\d+\.\d+)"[ \t]*$')
SEMVER_RE = re.compile(r"v?(\d+)\.(\d+)\.(\d+)")
NOT_RELEASED = "0.0.0"
LISTS_FILE = "known_marketplaces.json"
CATALOG_FILE = os.path.join(".claude-plugin", "marketplace.json")
NO_CATALOG = "installed without a catalog: no release check"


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


LINE_END_RE = re.compile(r"\r\n|\r|\n")


def person_lines(text):
    """The lines, cut at CRLF, a lone CR or a line feed, and at nothing else (G10.21)."""
    return LINE_END_RE.split(text)


def first_bad_byte(path):
    """The offset of the first byte that is not UTF-8, counted in bytes of the whole file."""
    with open(path, encoding="latin-1", newline="") as handle:
        raw = handle.read().encode("latin-1")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError as error:
        return error.start
    return 0


def reason_of(error):
    """The plain reason for a read error, such as 'Permission denied'."""
    return getattr(error, "strerror", None) or str(error)


def read_version(skill_dir):
    """(version, problem). The version is under metadata: in SKILL.md, or None when there is none."""
    path = os.path.join(skill_dir, "SKILL.md")
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError:
        return None, "{} is not UTF-8 text (its first bad byte is at offset {}), so it was not read".format(
            path, first_bad_byte(path))
    except OSError as error:
        return None, "cannot read {}: {}".format(path, reason_of(error))
    in_metadata = False
    for line in person_lines(text):
        if line.strip(BLANKS) == "":
            continue
        if line[0] not in BLANKS:
            in_metadata = line.strip(BLANKS) == "metadata:"
            continue
        if in_metadata:
            match = VERSION_RE.match(line)
            if match:
                return match.group(1), None
    return None, "{} names no version under metadata:".format(path)


def plugin_parts(skill_dir):
    """(catalog, plugin) when the path ends plugins/cache/CATALOG/PLUGIN/VERSION/skills/NAME, else None."""
    parts = os.path.abspath(skill_dir).split(os.sep)
    if len(parts) >= 7 and parts[-7:-5] == ["plugins", "cache"] and parts[-2:] == ["skills", SKILL_NAME]:
        return parts[-5], parts[-4]
    return None


def plugins_folder(skill_dir):
    """The plugins folder whose cache holds this copy: six levels above the skill folder."""
    folder = os.path.abspath(skill_dir)
    for _ in range(6):
        folder = os.path.dirname(folder)
    return folder


def as_version(text):
    """(major, minor, patch) for a version or a tag such as v0.5.0, else None."""
    if not isinstance(text, str):
        return None
    match = SEMVER_RE.fullmatch(text)
    return tuple(int(part) for part in match.groups()) if match else None


def local_time(moment):
    """A moment in this computer's local time, with its zone."""
    here = moment.astimezone()
    return here.strftime("%Y-%m-%d %H:%M ") + (here.tzname() or here.strftime("%z"))


def load_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def catalog_read(skill_dir):
    """(state, listed, updated). state is none (no catalog for this copy), unreadable, or listed; listed is the
    version the catalog's entry names; updated is when Claude Code last updated that copy of the catalog, or None."""
    parts = plugin_parts(skill_dir)
    if parts is None:
        return "none", None, None
    catalog, plugin = parts
    plugins = plugins_folder(skill_dir)
    try:
        lists = load_json(os.path.join(plugins, LISTS_FILE))
        entry = lists.get(catalog) if isinstance(lists, dict) else None
        if not isinstance(entry, dict) or not isinstance(entry.get("installLocation"), str):
            return "unreadable", None, None
        data = load_json(os.path.join(entry["installLocation"], CATALOG_FILE))
    except (OSError, ValueError):
        return "unreadable", None, None
    if not isinstance(data, dict) or not isinstance(data.get("plugins"), list):
        return "unreadable", None, None
    rows = [row for row in data["plugins"] if isinstance(row, dict) and row.get("name") == plugin]
    if not rows:
        return "none", None, None
    row = rows[0]
    source = row.get("source") if isinstance(row.get("source"), dict) else {}
    listed = as_version(row.get("version")) or as_version(source.get("ref"))
    if len(rows) > 1 or listed is None:
        return "unreadable", None, None
    updated = None
    stamp = entry.get("lastUpdated")
    if isinstance(stamp, str):
        try:
            updated = datetime.datetime.fromisoformat(re.sub(r"Z$", "+00:00", stamp))
        except ValueError:
            updated = None
        if updated is not None and updated.tzinfo is None:
            updated = None
    return "listed", listed, updated


def dotted(version):
    return ".".join(str(part) for part in version)


def release_line(version, state, listed, updated, now):
    """The second line (G10.37): what the catalog's copy says of this copy, never newest on a failed, partial or
    unrecorded read, nor on an older listing."""
    if version == NOT_RELEASED:
        return "not released: no release check"
    if state == "none":
        return NO_CATALOG
    at = local_time(now)
    if state != "listed":
        return "the catalog could not be read at {}: not known".format(at)
    have = as_version(version)
    if listed < have:
        return "the catalog's copy, read at {}, lists {}, older than this copy ({}): not known".format(
            at, dotted(listed), version)
    if updated is None:
        return ("the catalog's copy lists {}, read at {}; when that copy was last updated is not recorded: "
                "not known").format(dotted(listed), at)
    age = "; that copy was last updated {}".format(local_time(updated))
    if listed > have:
        return "newer released: {} (you have {}), read from its catalog at {}{}".format(dotted(listed), version, at, age)
    return "the newest released ({}), read from its catalog at {}{}".format(version, at, age)


def main(argv=None):
    keep_streams()  # R54: before any line
    # UTF-8 on every system: a pipe on Windows is otherwise the code page (G10.43). backslashreplace never raises.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = Parser(description="Print this copy's version, then whether its catalog lists a newer one. "
                                "Fetches nothing and changes nothing.")
    parser.parse_args(argv)
    version, problem = read_version(SKILL_DIR)
    if version is None:
        say("version: " + problem, err=True)
        say("Next: install a whole copy of the skill again, then run this again.", err=True)
        return 2
    now = datetime.datetime.now(datetime.timezone.utc)
    state, listed, updated = catalog_read(SKILL_DIR)
    say("Windstorm Helix Protocol {}.".format(version))
    say(release_line(version, state, listed, updated, now))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        flush_streams()
