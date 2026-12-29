#!/usr/bin/env python3
"""Say how to take this copy of the skill away. It changes nothing.

Usage:
  uninstall.py

The script only prints. It reads the version from its own SKILL.md, reads
Claude Code's plugin list when this copy is a plugin install, and looks at
its own folder and at the user-scope copy. It never lists or reads inside a
project, and it never deletes, moves, renames or writes anything. The commands
it prints are for you to run yourself, if you choose to.
"""

import os
import sys

FLOOR = (3, 9)
if sys.version_info < FLOOR:
    if sys.stderr is not None:
        try:
            print("uninstall: needs Python 3.9 or newer; this is {}.{}.{}".format(
                *sys.version_info[:3]), file=sys.stderr)
            print("Next: run it with Python 3.9 or newer.", file=sys.stderr)
            sys.stderr.flush()
        except OSError as error:  # R54: only a reader that has stopped (EPIPE, or EINVAL as Windows gives it)
            if not isinstance(error, BrokenPipeError) and error.errno != 22:
                raise
            os.dup2(os.open(os.devnull, os.O_WRONLY), 2)
    sys.exit(2)

import json
import re
import shlex
import unicodedata

CHECKS = ()

BLANKS = " \t"  # the only blanks in Markdown and YAML (G10.21): a space and a TAB
SHOWN = ("Cc", "Cf", "Cs", "Zl", "Zp")
NOTE = " (shown changed: it held a character that is not printed as it is)"
BACKSLASH = chr(92)

SKILL_NAME = "windstorm-helix-protocol"
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION_RE = re.compile(r'^[ \t]+version:[ \t]*"(\d+\.\d+\.\d+)"[ \t]*$')
USAGE = ("usage: uninstall.py [-h]\n"
         "Prints how to take this copy of the skill away. It changes nothing.\n")
# The shell the printed commands are for (G10.39): Windows PowerShell on native Windows, a POSIX shell elsewhere.
POWERSHELL = os.name == "nt"
POWERSHELL_LINE = "These commands are for Windows PowerShell."
# PowerShell ends a single-quoted string at any of these, not only at the apostrophe.
PS_QUOTES = ("\u2018", "\u2019", "\u201a", "\u201b")
# Each verb's Windows PowerShell form. A folder and a link go by Directory.Delete: it takes away only an empty
# folder or the link itself, and never asks; Remove-Item on a folder that still holds something asks whether to
# delete what is in it too.
POWERSHELL_FORMS = {"rm": "Remove-Item -LiteralPath {}", "rmdir": "[System.IO.Directory]::Delete({})",
                    "rmlink": "[System.IO.Directory]::Delete({})", "python3": "python {}"}
REPARSE_POINT = 0x400  # FILE_ATTRIBUTE_REPARSE_POINT: a link or a junction on Windows
DIRECTORY_FLAG = 0x10  # FILE_ATTRIBUTE_DIRECTORY: set on a link to a folder and on a junction, even one that leads nowhere
PS_PLAIN = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_@+=:./-]*")  # a word PowerShell takes as plain text, bare
REMOVALS = ("rm", "rmdir", "rmlink")
UNTYPED = "(no command: this path holds a character that cannot be typed as it is shown)"
# R63: on Windows, python.org's install manager installs a Python by itself for a launch whose script is not found,
# unless this setting is 0. Every printed PowerShell line that runs a script by Python sets it first.
PY_SETTING = "$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; "
PY_ALSO = "   If python is not found (python.org's installer can leave python.exe off PATH), the same line with py -3:"
SOURCE_KIND = "the source folder, not an installed copy"
UNREAD_KIND = "its kind could not be read"  # a comparison it hangs on could not be read (G10.57)
SYMLINK_TAG, JUNCTION_TAG = 0xA000000C, 0xA0000003  # Windows' reparse tags of a symbolic link and a junction
MARKED_KIND = "a place Windows marks specially"  # any other reparse point, such as a cloud sync's (G10.61)
CLOUD_NEXT = ("   Next: this copy may be kept by a cloud sync such as OneDrive; taking it away removes it there too. "
              "If that is what you want, take this copy away by hand.")
AGENT_LINE = ("For an agent: give the person the lines below whole, word for word, "
              "before anything else.")
PLUGIN_FILE = os.path.join(".claude", "plugins", "installed_plugins.json")
NEXT_RERUN = "Next: run it again with no arguments."

# The files this version ships, relative to the skill folder, with "/" as separator (G10.22).
SHIPPED = (
    "SKILL.md",
    "assets/BUILDER-BRIEF.md",
    "assets/GAUNTLET-PROMPT.md",
    "assets/READTHROUGH-PROMPT.md",
    "assets/SCAN-TEMPLATE.md",
    "assets/STRAND-TEMPLATE.md",
    "references/build.md",
    "references/encode.md",
    "references/examples/non-code-strand.md",
    "references/field-lessons.md",
    "references/replicate.md",
    "references/verify-repair.md",
    "scripts/codon_check.py",
    "scripts/scan_check.py",
    "scripts/skill_check.py",
    "scripts/uninstall.py",
    "scripts/version.py",
    "scripts/wording_check.py",
)
SHIPPED_FOLDERS = tuple(sorted({"/".join(rel.split("/")[:count])
                                for rel in SHIPPED
                                for count in range(1, len(rel.split("/")))}))
PYCACHE = "scripts/__pycache__"
SCRIPT_STEMS = tuple(rel.split("/")[1][:-3] for rel in SHIPPED if rel.startswith("scripts/"))
LIST_TAIL = "helix/ and DNA-STRAND-MASTER-PLAN.md in each project where the playbook ran"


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
    """Print one line through shown(). Every line this script prints goes through here."""
    text, changed = shown(line)
    if changed:
        text += NOTE
    stream = sys.stderr if err else sys.stdout
    try:
        print(text, file=stream)
    except OSError as error:
        let_go(error, stream)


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


def read_version(skill_dir):
    """(version, problem). The version is under metadata: in SKILL.md, or None when there is none.

    problem is None when SKILL.md was read. Otherwise it says why it was not (G10.21: the rest is still printed).
    """
    path = os.path.join(skill_dir, "SKILL.md")
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError:
        return None, "{} is not UTF-8 text (its first bad byte is at offset {}), so it was not read".format(
            path, first_bad_byte(path))
    except OSError as error:
        if not isinstance(error, FileNotFoundError):
            SKILL_MD_UNREAD.append(error)
        return None, "cannot read {}: {}".format(path, getattr(error, "strerror", None) or str(error))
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
    return None, None


def plugin_parts(skill_dir):
    """(catalog, plugin) when the path ends plugins/cache/CATALOG/PLUGIN/VERSION/skills/NAME, else None."""
    parts = os.path.abspath(skill_dir).split(os.sep)
    if len(parts) >= 7 and parts[-7:-5] == ["plugins", "cache"] and parts[-2:] == ["skills", SKILL_NAME]:
        return parts[-5], parts[-4]
    return None


def kind_of(skill_dir):
    """Whether this copy is a link, a plugin install, a folder copy in a project or user scope, or the source."""
    if marked_tag(skill_dir) is not None:
        return MARKED_KIND
    if is_link(skill_dir):
        return "a link"
    if plugin_parts(skill_dir) is not None:
        return "a plugin install"
    parent = os.path.dirname(skill_dir)
    grandparent = os.path.dirname(parent)
    target = claude_target()[0]
    if os.path.basename(parent) == "skills":
        # in a project's .claude, or in the user scope of this terminal's Claude Code (G10.25)
        if os.path.basename(grandparent) == ".claude":
            return "a folder copy"
        if target is not None:
            same = same_place(grandparent, target)
            if same is None:
                return UNREAD_KIND  # never the source with nothing to take away (G10.57)
            if same:
                return "a folder copy"
    return SOURCE_KIND


UNREAD = []  # each place that could not be read: the exit is then 2 (G8.1), and the rest is still printed


UNREAD_WHY = {}  # the reason for each place a comparison could not read (G10.57)
SKILL_MD_UNREAD = []  # the error when SKILL.md could not be read other than as not there (G10.58)


def not_read(place):
    UNREAD.append(place)


def last_unread():
    """(place, reason): the last place not read, with a comparison's reason for it."""
    place = UNREAD[-1]
    return place, UNREAD_WHY.get(place, "")


def same_entry(one, other):
    """Whether two paths name the same entry: the same folder holding it, and the same last name. None when the
    folders' comparison could not be read (G10.57).

    Never follows the entry itself, so a link in the user scope is not taken for what it points at.
    """
    one, other = os.path.abspath(one), os.path.abspath(other)
    return (os.path.basename(one) == os.path.basename(other)
            and same_place(os.path.dirname(one), os.path.dirname(other)))


def same_place(one, other):
    """Whether two paths name the same file or folder: as files when both can be found, as paths when one is not
    there. None when a read of either fails otherwise (G10.57): that place is named as not read, with its reason,
    and the caller prints no step that hangs on the answer; the paths' text is never the answer then."""
    try:
        return os.path.samefile(one, other)
    except (FileNotFoundError, NotADirectoryError, ValueError):
        return os.path.normpath(os.path.abspath(one)) == os.path.normpath(os.path.abspath(other))
    except OSError as error:
        place = os.fsdecode(error.filename) if error.filename is not None else os.path.abspath(one)
        not_read(place)
        UNREAD_WHY[place] = reason_of(error)
        return None


def typeable(path):
    """Whether a path can be typed as it is shown: shown() leaves it as it is, and in PowerShell it holds none of the
    characters that end a single-quoted string but the apostrophe, which quoted() doubles."""
    return not shown(path)[1] and not (POWERSHELL and any(mark in path for mark in PS_QUOTES))


def quoted(path):
    """The path as one word of the shell the commands are for: shlex.quote, or in PowerShell a word it reads as plain
    left bare, as shlex leaves one (a plugin's key), and any other in single quotes (every Windows path: it holds a
    backslash)."""
    if POWERSHELL:
        if PS_PLAIN.fullmatch(path):
            return path
        return "'" + "''".join(path.split("'")) + "'"
    return shlex.quote(path)


def command_line(verb, path):
    """The verb and the quoted path, in the words of the shell the commands are for; no command when the path cannot
    be typed as it is shown. rmlink takes away a link (rm in a POSIX shell).

    In PowerShell a removal names the path in full: Directory.Delete reads a relative path against the process's
    folder, which is not PowerShell's current location after a Set-Location. A link to a folder (a symbolic link or a
    junction) goes by Directory.Delete, which takes the link only; a link to a file by Remove-Item."""
    if POWERSHELL and verb in REMOVALS:
        path = os.path.abspath(path)
    if not typeable(path):
        return UNTYPED
    if POWERSHELL:
        if verb == "rmlink" and not link_to_folder(path):
            verb = "rm"
        return POWERSHELL_FORMS.get(verb, verb + " {}").format(quoted(path))
    return ("rm" if verb == "rmlink" else verb) + " " + quoted(path)


def link_to_folder(path):
    """On Windows: whether the link is to a folder (the flag is on the link itself, so a link that leads nowhere is
    still told). Elsewhere, and when the entry cannot be read: whether it leads to a folder now."""
    try:
        attributes = getattr(os.lstat(path), "st_file_attributes", None)
    except OSError:
        attributes = None
    if attributes is not None:
        return bool(attributes & DIRECTORY_FLAG)
    return os.path.isdir(path)


def reparse_tag(path):
    """The entry's own reparse tag on Windows, never following it: 0 for none; None where lstat fails, or on a system
    without reparse points."""
    try:
        info = os.lstat(path)
    except OSError:
        return None
    attributes = getattr(info, "st_file_attributes", None)
    if attributes is None:
        return None
    return getattr(info, "st_reparse_tag", 0) if attributes & REPARSE_POINT else 0


def is_link(path):
    """Whether the entry is a link: a symbolic link, or a junction, which os.path.islink does not see before Python
    3.12. On Windows only those two reparse tags make a link (G10.61); any other reparse point is not one
    (marked_tag). Where no tag can be read, a readable target counts: readlink answers only for a link. Never
    follows the entry. The one judge of a link here (G10.58)."""
    if os.path.islink(path):
        return True
    tag = reparse_tag(path)
    if tag is not None:
        return tag in (SYMLINK_TAG, JUNCTION_TAG)
    try:
        os.readlink(path)
        return True
    except (OSError, ValueError, NotImplementedError):
        return False


def marked_tag(path):
    """The tag of a reparse point that is not a link (a cloud sync's placeholder, say), or None (G10.61)."""
    tag = reparse_tag(path)
    return tag if tag and tag not in (SYMLINK_TAG, JUNCTION_TAG) else None


def marked_reason(tag):
    """The words for a place that carries another reparse point: what it is, its tag, and that it is not a link."""
    return "{}, reparse tag 0x{:08X}, not a link".format(MARKED_KIND, tag)


def reached_by_link(path):
    """Whether the entry is a link or a junction, never following it (G10.58): is_link, the one judge."""
    return is_link(path)


def link_on_the_way(folder):
    """The nearest folder above this copy's folder that is a link or a junction, or None."""
    here = os.path.dirname(folder)
    while here and os.path.dirname(here) != here:
        if reached_by_link(here):
            return here
        here = os.path.dirname(here)
    return None


def unread_copy_lines(link, error):
    """Block 2 for a folder copy whose SKILL.md could not be read through a link: no step under it (G10.58)."""
    not_read(link)
    try:
        target = os.readlink(link)
        leads, folder = "which leads to " + target, "the folder itself, " + target + ","
    except (OSError, ValueError, NotImplementedError) as problem:
        leads = "where it leads could not be read ({})".format(reason_of(problem))
        folder = "the folder itself"
    return ["2. {} could not be read ({}), and this copy is reached through the link {}, {}; no step is printed "
            "for a path under it.".format(os.path.join(SKILL_DIR, "SKILL.md"), reason_of(error), link, leads),
            "   Next: put {} in place of the link {}, then run this script again.".format(folder, link)]


def reason_of(error):
    """The plain reason for an OS error, such as 'Permission denied'."""
    return getattr(error, "strerror", None) or str(error)


def why_not_absent(path):
    """Asked where the system says a path is not there: None when that is so, or the error that says why it is not
    known. Windows says "path not found" also where a part of the path is a file, when Linux and macOS say "not a
    directory", so the nearest part above that is there is read: a folder makes the answer true (G10.22, row R57)."""
    part = os.path.dirname(os.path.abspath(path))
    while True:
        try:
            kind = os.stat(part).st_mode & FILE_TYPE
        except FileNotFoundError:
            above = os.path.dirname(part)
            if above == part:
                return None
            part = above
            continue
        except OSError as error:
            return error
        return None if kind == FOLDER_TYPE else NotADirectoryError(NOT_A_FOLDER, "Not a directory", part)


def plugins_folder(skill_dir):
    """The plugins folder whose cache holds this copy: six levels above the skill folder."""
    folder = os.path.abspath(skill_dir)
    for _ in range(6):
        folder = os.path.dirname(folder)
    return folder


def plugin_listing(key, list_path):
    """(state, rows, reason). State is listed, not listed, or unreadable; rows are the key's rows when listed."""
    try:
        with open(list_path, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return "unreadable", None, "the file is missing"
    except OSError as error:
        return "unreadable", None, reason_of(error)
    except ValueError:
        return "unreadable", None, "the file is not JSON"
    if not isinstance(data, dict) or not isinstance(data.get("plugins"), dict):
        return "unreadable", None, "its plugins entry is not an object"
    plugins = data["plugins"]
    if key not in plugins:
        return "not listed", None, ""
    entry = plugins[key]
    if not isinstance(entry, list) or not entry:
        return "unreadable", None, "its entry holds no row"
    for number, row in enumerate(entry, 1):
        if not isinstance(row, dict) or not isinstance(row.get("installPath"), str):
            return "unreadable", None, "its row {} has no installPath".format(number)
        if not isinstance(row.get("scope"), str):
            return "unreadable", None, "its row {} has no scope".format(number)
        if row["scope"] not in ("user", "project", "local"):
            return "unreadable", None, "its row {} has a scope this script does not know".format(number)
        if row["scope"] != "user" and not isinstance(row.get("projectPath"), str):
            return "unreadable", None, "its row {} ({} scope) has no projectPath".format(number, row["scope"])
    return "listed", entry, ""


def list_next(key, where=None):
    """The one next step when no uninstall command is printed: Claude Code's own list."""
    if where is None:
        head = "   Next: run this, and look for {} in what it prints:".format(key)
    else:
        head = "   Next: run this in a terminal whose Claude Code uses {}, and look for {} in what it prints:".format(
            where, key)
    return [head] + claude_lines("   claude plugin list")


def claude_lines(line):
    """A printed line that runs claude by name and, in PowerShell, what to do when claude is not found (R60): Claude
    Code's installer may leave its folder off the user PATH, so the same line is given with the full path to
    claude.exe, and a new terminal reads the PATH once the folder is added. A path that holds [ is given no & line:
    PowerShell reads the word after & as a pattern (R65)."""
    body = line.lstrip(" ")
    if not POWERSHELL or not body.startswith("claude "):
        return [line]
    rest = body[len("claude "):]
    exe = os.path.join(os.path.expanduser("~"), ".local", "bin", "claude.exe")
    lines = [line, "   If PowerShell says claude is not recognized: Claude Code's installer may have left "
                   "%USERPROFILE%\\.local\\bin off your user PATH. Run the same line with the full path:"]
    if typeable(exe) and "[" not in exe:
        lines.append("   & " + quoted(exe) + " " + rest)
    else:
        lines.append("   (the full path, " + exe + ", cannot be typed as it is shown here)")
    lines.append("   or add that folder to your user PATH and open a new terminal.")
    return lines


def claude_target():
    """(folder, why): the Claude Code folder a claude command typed in this terminal acts on, or why it is not known.

    It is CLAUDE_CONFIG_DIR when this script's own environment holds it (a relative value is read against
    the current folder), else .claude in the home (HOME, or USERPROFILE on Windows). An empty
    CLAUDE_CONFIG_DIR is not "unset": where it reads is not known.
    """
    value = os.environ.get("CLAUDE_CONFIG_DIR")
    if value is not None:
        if value == "":
            return None, "CLAUDE_CONFIG_DIR is empty"
        return os.path.abspath(value), None
    why = home_problem()
    if why is not None:
        return None, why
    return os.path.join(os.path.expanduser("~"), ".claude"), None


def python_lines(line):
    """A line that runs a script by Python, as command_line gives it ("python3 WORD", or "python WORD" in
    PowerShell), as the lines the person types (R63). In PowerShell the install manager's setting comes first, so a
    script that is not found installs no Python, and the same line follows with py -3, for an install that left
    python.exe off PATH."""
    if not POWERSHELL or line == UNTYPED:
        return ["   " + line]
    word = line[len("python "):]
    return ["   " + PY_SETTING + "python " + word, PY_ALSO, "   " + PY_SETTING + "py -3 " + word]


def other_rows(rows):
    """Each row named with its scope, version and folder, and that folder's own script when it is there (R63): its
    path comes from Claude Code's list, and the folder may be gone. Three answers: there, not there, or could not be
    read, with the reason; a step only for the first."""
    lines = []
    for row in rows:
        version = row.get("version") if isinstance(row.get("version"), str) else "could not be read"
        head = "   - {} scope, version {}, at {}; its own script".format(row["scope"], version, row["installPath"])
        script = os.path.join(row["installPath"], "skills", SKILL_NAME, "scripts", "uninstall.py")
        state, reason = inspect_place(script, False)
        if state == "there":
            lines.append(head + ":")
            lines.extend(python_lines(command_line("python3", script)))
        elif state == "not there":
            lines.append(head + " is not there, so no step is printed.")
        else:
            not_read(script)
            lines.append(head + ", {}, could not be read ({}), so no step is printed.".format(script, reason))
    return lines


def plugin_lines(key, skill_dir):
    """Block 2 for a plugin install (G10.14): a command for each row at this folder, or why there is none.

    The list read is the one beside this copy's own cache; the rows are those whose installPath is this
    copy's plugin folder. Commands are printed only when this copy's Claude Code folder is the one a
    claude command in this terminal acts on.
    """
    plugins = plugins_folder(skill_dir)
    claude_folder = os.path.dirname(plugins)
    list_path = os.path.join(plugins, "installed_plugins.json")
    install = os.path.dirname(os.path.dirname(os.path.abspath(skill_dir)))
    target, why = claude_target()
    here = target is not None and same_place(claude_folder, target)
    state, rows, reason = plugin_listing(key, list_path)
    if state == "not listed":
        return ["2. This copy is a plugin install ({}), and Claude Code's list beside it ({}) does not hold it, "
                "so the plugin is already off; nothing to take away. The folder under plugins/cache is "
                "Claude Code's own.".format(key, list_path)]
    if state == "unreadable":
        not_read(list_path)
        return (["2. This copy is a plugin install ({}), but Claude Code's plugin list beside it ({}) could not "
                 "be read ({}), so no step is printed.".format(key, list_path, reason)]
                + list_next(key, None if here else claude_folder))
    answers = [(row, same_place(row["installPath"], install)) for row in rows]
    if any(same is None for _, same in answers):
        place, reason = last_unread()
        return (["2. This copy is a plugin install ({}), held by Claude Code's list ({}). {} could not be read ({}), "
                 "so which of its rows is this copy's is not known; no step is printed.".format(
                     key, list_path, place, reason)] + list_next(key, None if here else claude_folder))
    mine = [row for row, same in answers if same]
    others = [row for row, same in answers if not same]
    if not mine:
        return (["2. This copy is a plugin install ({}), but Claude Code's list ({}) holds it at another folder, "
                 "not this one, so no step here takes it off. This folder is Claude Code's own cache. "
                 "What the list holds:".format(key, list_path)] + other_rows(rows))
    if why is not None:
        not_read("the Claude Code folder of this terminal")
        return (["2. This copy is a plugin install ({}), held by Claude Code's list in {}. The Claude Code folder "
                 "a claude command in this terminal acts on could not be read ({}), so no step is "
                 "printed.".format(key, claude_folder, why)] + list_next(key, claude_folder))
    if here is None:
        place, reason = last_unread()
        return (["2. This copy is a plugin install ({}), held by Claude Code's list in {}. {} could not be read ({}), "
                 "so whether a claude command in this terminal acts on that folder is not known; no step is "
                 "printed.".format(key, claude_folder, place, reason)] + list_next(key, claude_folder))
    if not here:
        return (["2. This copy is a plugin install ({}), held by Claude Code's list in {}. A claude command in "
                 "this terminal acts on {}, not on that folder, so no step is printed.".format(
                     key, claude_folder, target)] + list_next(key, claude_folder))
    lines = ["2. This copy is a plugin install ({}). To take the plugin off, run in this terminal, "
             "one line for each place Claude Code's list holds it at this folder:".format(key)]
    value = os.environ.get("CLAUDE_CONFIG_DIR")
    relative = value is not None and value != "" and not os.path.isabs(value)
    held_back = False
    for row in mine:
        if row["scope"] != "user" and relative:
            # Typed in the project's folder, the relative value names another place (G10.25).
            lines.append("   For the project's folder {} ({} scope): no command, because CLAUDE_CONFIG_DIR is the "
                         "relative path {}, which a command typed there reads against that folder.".format(
                             row["projectPath"], row["scope"], value))
            held_back = True
            continue
        if row["scope"] != "user":
            project = row["projectPath"]
            if not typeable(project):
                lines.append("   From the project's folder " + project + ", run:")
            else:
                lines.append("   From the project's folder " + quoted(project) + ", run:")
        lines.extend(claude_lines("   " + command_line("claude plugin uninstall --scope " + row["scope"], key)))
    lines.append("   Each line takes off one row of Claude Code's list, the one it names; the folder under "
                 "plugins/cache is Claude Code's own: no step here names a path inside it or deletes there. "
                 "Claude Code may delete that folder later, with anything put in it by hand.")
    if held_back:
        lines.append("   Next: set CLAUDE_CONFIG_DIR to the full path {} and run this script again.".format(target))
    if others:
        lines.append("   Claude Code's list also holds it at another folder; no step here takes those off:")
        lines.extend(other_rows(others))
    return lines


def inspect_place(path, want_dir):
    """(state, reason): state is there, not there, or could not be read, for one place of the copy."""
    try:
        os.lstat(path)
    except FileNotFoundError:
        error = why_not_absent(path)
        return ("not there", None) if error is None else ("could not be read", reason_of(error))
    except OSError as error:
        return "could not be read", reason_of(error)
    tag = marked_tag(path)
    if tag is not None:
        return "could not be read", marked_reason(tag)
    if is_link(path):
        return "could not be read", "it is a link, not a " + ("folder" if want_dir else "file")
    if want_dir and os.path.isdir(path):
        return "there", None
    if not want_dir and os.path.isfile(path):
        return "there", None
    if os.path.isdir(path):
        return "could not be read", "it is a folder, not a file"
    if want_dir:
        return "could not be read", "it is a file, not a folder"
    return "could not be read", "it is not a plain file"


def copy_path(root, path):
    """The path under root as '/'-separated text; the copy's own folder is ""."""
    parts = [part for part in os.path.relpath(path, root).split(os.sep) if part != "."]
    return "/".join(parts)


def walk_copy(root):
    """(files, folders, unlisted): what the copy holds, as '/'-separated paths from root.

    unlisted is (path, reason) for each folder that cannot be listed.
    """
    files, folders, unlisted = [], [], []

    def on_error(error):
        unlisted.append((copy_path(root, error.filename), reason_of(error)))

    for folder, dirs, names in os.walk(root, onerror=on_error):
        here = copy_path(root, folder)
        prefix = here + "/" if here else ""
        folders.extend(prefix + name for name in sorted(dirs))
        files.extend(prefix + name for name in sorted(names))
    return files, folders, unlisted


def parent_of(rel):
    """The folder a copy path sits in; the copy's own folder is "" and its parent is None."""
    return rel.rpartition("/")[0]


def depth_of(rel):
    return 0 if rel == "" else rel.count("/") + 1


def is_python_cache(rel):
    """A file under scripts/__pycache__ whose name starts with a shipped script's name and a dot."""
    head, _, name = rel.rpartition("/")
    return head == PYCACHE and any(name.startswith(stem + ".") for stem in SCRIPT_STEMS)


def survey_copy(root):
    """What a folder copy holds (G10.22): its places, its steps, and what is the person's.

    Returns (bad, skill_files, removable, person_files, named, holders): bad maps a place to its
    reason; skill_files are the files this version ships (and Python's); removable is every copy
    folder that will be empty, the copy's own folder as ""; named is every path of the person's;
    holders are the copy's folders that stay because they hold one.
    """
    files, folders, unlisted = walk_copy(root)
    bad = {}
    for rel, reason in unlisted:
        bad.setdefault(rel, reason)
    present_files, present_folders = set(), set()
    for rel in SHIPPED:
        state, reason = inspect_place(os.path.join(root, *rel.split("/")), want_dir=False)
        if state == "could not be read":
            bad.setdefault(rel, reason)
        elif state == "there":
            present_files.add(rel)
    # Python's cache folder is read as the shipped folders are, never taken for this copy's by its name alone: a walk
    # goes into a junction, so its files would be another folder's (G10.62).
    for rel in SHIPPED_FOLDERS + ((PYCACHE,) if PYCACHE in folders else ()):
        state, reason = inspect_place(os.path.join(root, *rel.split("/")), want_dir=True)
        if state == "could not be read":
            bad.setdefault(rel, reason)
        elif state == "there":
            present_folders.add(rel)

    skill_files = set(present_files)
    person_files = []
    for rel in files:
        if rel in bad or rel in present_files:
            continue
        full = os.path.join(root, *rel.split("/"))
        if is_python_cache(rel) and os.path.isfile(full) and not is_link(full) and marked_tag(full) is None:
            skill_files.add(rel)
        else:
            person_files.append(rel)
    copy_folders = set(present_folders)
    person_folders = []
    for rel in folders:
        if rel in bad:
            continue
        if rel == PYCACHE or rel in present_folders:
            copy_folders.add(rel)
        else:
            person_folders.append(rel)

    entries = {}
    for rel in list(skill_files) + person_files + list(copy_folders) + person_folders:
        entries.setdefault(parent_of(rel), []).append(rel)
    removable = set(skill_files)
    for folder in sorted(copy_folders | {""}, key=lambda rel: (-depth_of(rel), rel)):
        if all(kid in removable for kid in entries.get(folder, [])):
            removable.add(folder)

    named = set(person_files) | set(person_folders)
    holders = set()
    for rel in named:
        ancestor = parent_of(rel)
        while True:
            holders.add(ancestor)
            if ancestor == "":
                break
            ancestor = parent_of(ancestor)
    holders -= named | removable
    return bad, skill_files, removable, person_files, named, holders


def copy_block(root):
    """Block 2 for a folder copy (G10.22). Returns (lines, person's files)."""
    bad, skill_files, removable, person_files, named, holders = survey_copy(root)

    def full(rel):
        return root if rel == "" else os.path.join(root, *rel.split("/"))

    if bad:
        not_read(root)
        lines = ["2. Some of this copy could not be read, so no step is printed:"]
        for rel in sorted(bad):
            lines.append("   - {}: could not be read ({})".format(full(rel), bad[rel]))
        marked = [rel for rel in bad if bad[rel].startswith(MARKED_KIND)]
        if len(marked) < len(bad):
            lines.append("   Next: look at those places yourself; when they can be read, run this script again.")
        if marked:
            lines.append(CLOUD_NEXT)
        return lines, sorted(named)
    lines = ["2. To take this copy away, run these commands in order. They remove only the files this "
             "version ships, and each folder once it is empty:"]
    for rel in sorted(skill_files):
        lines.append("   " + command_line("rm", full(rel)))
    for rel in sorted(removable, key=lambda item: (-depth_of(item), item)):
        if rel == "" or rel in SHIPPED_FOLDERS or rel == PYCACHE:
            lines.append("   " + command_line("rmdir", full(rel)))
    if named:
        lines.append("   These are not files this version ships (yours, or left by another version of the skill), "
                     "and no step removes them:")
        for rel in sorted(named):
            lines.append("   - " + full(rel))
        lines.append("   The folders that hold them stay too, so the commands above leave them in place:")
        for rel in sorted(holders):
            lines.append("   - " + full(rel))
    return lines, sorted(named)


HOME_VAR = "USERPROFILE" if os.name == "nt" else "HOME"  # where Python reads "~" on this system


def home_problem():
    """Why the home cannot be used to find the user-scope copy, or None. A home variable that is empty or relative
    is not a home: HOME, or on Windows USERPROFILE, the one Python reads there."""
    value = os.environ.get(HOME_VAR)
    if value is None:
        return None  # Python then asks the system for this account's home
    if value == "":
        return HOME_VAR + " is empty"
    if not os.path.isabs(value):
        return "{} is {}, not an absolute path".format(HOME_VAR, value)
    return None


NOT_A_FOLDER = 20  # ENOTDIR, the same number on Linux, macOS and Windows
FILE_TYPE, FOLDER_TYPE, REGULAR_TYPE = 0o170000, 0o040000, 0o100000  # st_mode's type bits, as in stat.h
ELOOP = 40 if sys.platform.startswith("linux") else 62  # "too many levels of symbolic links" (Linux, BSD and macOS)
WINDOWS_LOOP = 1921  # Windows' answer for a link that leads round: "The name of the file cannot be resolved"


EXTENDED = BACKSLASH * 2 + "?" + BACKSLASH  # Windows' extended-length prefix, as readlink can give it
EXTENDED_UNC = EXTENDED + "UNC" + BACKSLASH
DRIVE_PATH = re.compile(r"[A-Za-z]:" + re.escape(BACKSLASH))


def plain_target(points, windows=os.name == "nt"):
    """A link's target as a person and Windows' own tools show it, for the words only (no step or check uses it): on
    Windows, readlink can give a target that is not there in the extended-length form. Before a drive path the prefix
    is left out, and a share's form is shown as two backslashes; any other form (a volume's, say) is shown whole."""
    if not windows:
        return points
    if points.startswith(EXTENDED_UNC):
        return BACKSLASH * 2 + points[len(EXTENDED_UNC):]
    if points.startswith(EXTENDED) and DRIVE_PATH.match(points, len(EXTENDED)):
        return points[len(EXTENDED):]
    return points


def leads_nowhere(user):
    """Line 3 for a user-scope link that leads to nothing: rm takes the link away (G10.26)."""
    try:
        points = plain_target(os.readlink(user))
    except OSError as error:
        points = "where it leads could not be read: " + reason_of(error)
    return ["   For every project (user scope), a link that leads nowhere is there ({}); "
            "to take it away, run:".format(points),
            "   " + command_line("rmlink", user),
            "   This removes the link only."]


def user_copy_lines(user, why=None):
    """The user-scope answer of line 3 (G10.11), the entry named by its kind (G10.26)."""
    if why is not None:
        not_read("the user scope")
        return ["   For every project (user scope): could not be read ({}), so no step is printed.".format(why)]

    def unread(place, error):
        not_read(place)
        return ["   For every project (user scope): {} could not be read ({}), so no step is printed.".format(
            place, reason_of(error))]

    try:
        os.lstat(user)
    except FileNotFoundError:
        error = why_not_absent(user)
        return ["   For every project (user scope): not installed."] if error is None else unread(user, error)
    except OSError as error:
        return unread(user, error)
    script = os.path.join(user, "scripts", "uninstall.py")

    # Each read has three answers (G10.26): there, not there (the system says "not found"), or could not be read.
    try:
        entry = os.stat(user)  # where a link leads, or the entry itself
    except (FileNotFoundError, NotADirectoryError):
        return leads_nowhere(user)
    except OSError as error:
        if error.errno == ELOOP or getattr(error, "winerror", None) == WINDOWS_LOOP:
            # a link that leads round to itself: it leads nowhere, and the step takes the link away
            return leads_nowhere(user)
        return unread(user, error)
    same = same_place(user, SKILL_DIR) if is_link(user) else False
    if same is None:
        place, reason = last_unread()
        return ["   For every project (user scope): {} could not be read ({}), so whether the link {} leads to this "
                "copy is not known; no step is printed.".format(place, reason, user)]
    if same:
        # Its own script is this one, gone once the steps above are taken; rm on a link works either way.
        return ["   For every project (user scope), a link to this copy is there; to take it away, run:",
                "   " + command_line("rmlink", user),
                "   This removes the link only."]
    if entry.st_mode & FILE_TYPE != FOLDER_TYPE:
        return ["   For every project (user scope): {} is a file, not a copy of the skill, so no step "
                "is printed.".format(user)]
    try:
        found = os.stat(script)
    except (FileNotFoundError, NotADirectoryError):
        found = None
    except OSError as error:
        return unread(script, error)
    if found is None or found.st_mode & FILE_TYPE != REGULAR_TYPE:
        return ["   For every project (user scope): {} is a folder that holds no scripts/uninstall.py, so no step "
                "is printed.".format(user)]
    return (["   For every project (user scope), it is installed here too; run its own script:"]
            + python_lines(command_line("python3", script)))


def main(argv):
    keep_streams()  # R54: before any line
    # UTF-8 on every system: a pipe on Windows is otherwise the code page (G10.43). backslashreplace never raises.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="backslashreplace")
    if len(argv) == 2 and argv[1] in ("-h", "--help"):
        for line in USAGE.rstrip("\n").split("\n"):
            say(line)
        return 0
    if len(argv) > 1:
        for line in USAGE.rstrip("\n").split("\n"):
            say(line, err=True)
        say(NEXT_RERUN, err=True)
        return 2

    version, problem = read_version(SKILL_DIR)
    kind = kind_of(SKILL_DIR)
    target, why_no_target = claude_target()  # the user scope is this terminal's Claude Code folder's skills (G10.25)
    project_path = ".claude/skills/" + SKILL_NAME
    user = os.path.join(target, "skills", SKILL_NAME) if target is not None else None
    shown_version = version if version else "version: could not be read"
    header = ("Windstorm Helix Protocol {}: leaving. This script changes nothing; "
              "it only prints.".format(shown_version))

    if problem is not None:
        say("uninstall: " + problem, err=True)
    if POWERSHELL:
        say(POWERSHELL_LINE)  # the shell named first (G10.39)
    say(AGENT_LINE)
    say(header)
    say("1. This copy of the skill: {} ({}).".format(SKILL_DIR, kind))
    person_files = []
    if kind == SOURCE_KIND:
        block = ["2. nothing to take away: this is the source folder, not an installed copy."]
    elif kind == UNREAD_KIND:
        place, reason = last_unread()
        block = ["2. {} could not be read ({}), so whether this copy is in the skills of the Claude Code folder this "
                 "terminal uses is not known; no step is printed.".format(place, reason)]
    elif kind == MARKED_KIND:
        not_read(SKILL_DIR)
        block = ["2. {} is {} (reparse tag 0x{:08X}), not a link, so no step is printed for it.".format(
            SKILL_DIR, MARKED_KIND, marked_tag(SKILL_DIR)), CLOUD_NEXT]
    elif kind == "a link":
        block = ["2. To take this copy away, run:",
                 "   " + command_line("rmlink", SKILL_DIR),
                 "   This removes the link only; the folder it points to stays."]
    elif kind == "a plugin install":
        block = plugin_lines(plugin_parts(SKILL_DIR)[1] + "@" + plugin_parts(SKILL_DIR)[0], SKILL_DIR)
    elif SKILL_MD_UNREAD and link_on_the_way(SKILL_DIR) is not None:
        block = unread_copy_lines(link_on_the_way(SKILL_DIR), SKILL_MD_UNREAD[-1])
    else:
        block, person_files = copy_block(SKILL_DIR)
    for line in block:
        say(line)
    say("3. In any other project where the skill is installed, run its own script from that project's folder:")
    if POWERSHELL:
        for line in python_lines("python " + BACKSLASH.join(project_path.split("/") + ["scripts", "uninstall.py"])):
            say(line)
        say("   Typed outside that project's folder, the path is not found. With the setting at 0 nothing is "
            "installed: Python says it cannot open the file, or, with no Python at all, the install manager says no "
            "runtime is installed.")
    else:
        say("   python3 " + project_path + "/scripts/uninstall.py")
    if why_no_target is not None:
        for line in user_copy_lines(user, why_no_target):
            say(line)
    else:
        same = same_entry(SKILL_DIR, user)
        if same is None:
            place, reason = last_unread()
            say("   For every project (user scope): {} could not be read ({}), so whether {} is this copy is not "
                "known; no step is printed.".format(place, reason, user))
        elif not same:
            for line in user_copy_lines(user):
                say(line)
    say("4. What stays yours: in each project where the playbook ran, the helix/ "
        "folder and DNA-STRAND-MASTER-PLAN.md. They are your work. Nothing here "
        "deletes them, and an agent does not delete them, or offer to, unless you "
        "ask in your own words.")
    say("5. This skill runs no service, timer or hook. If you installed it by the README's lines, the folder "
        "windstorm-helix-protocol they made may still be where you typed them; this script does not look for it. "
        "The install put nothing of yours in it. Look inside before you delete it.")
    listed = [rel for rel in person_files] + [LIST_TAIL]
    say("6. What stays: " + ", ".join(listed) + ". If the protocol starts again in a project that holds "
        "helix/ or DNA-STRAND-MASTER-PLAN.md, it reads them as they are, names the next codon it finds, "
        "and asks before going on.")
    return 2 if problem is not None or UNREAD else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    finally:
        flush_streams()
