# On Windows

The [README](../README.md) says what to install first, and has the install lines and the way out. This page has the rest.

## When a line answers something else

1. `python` answers "Python was not found": only the Store's alias answers, and Python is not on this account's PATH. Install it from python.org. If its installer shows a box "Add python.exe to PATH", tick it. Then open a new PowerShell and type `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python --version`: it must print 3.9 or newer. No step here opens the Store.
2. Do not type a Linux and macOS line there. Where only python.org's install manager is there, a `python`, `python3` or `py` line whose script is missing installs a Python by itself, and Windows PowerShell does not expand a leading `~`, so a Linux and macOS line typed there names a script that is missing. Each Windows line here that runs a script sets `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'` first, so it installs nothing.

## Feature by feature

What works on native Windows, feature by feature (WSL is its own world: inside it, use the Linux lines):

- Installing: the README's lines.
- The checks (`codon_check.py`, `wording_check.py`, `skill_check.py`, `scan_check.py`) run with `python`. Each chapter that hands a check gives its line for each system, and a check the Store's alias answered is not counted as run. Known limit: on an account with neither Python nor the Store's alias, PowerShell says that `python` "is not recognized" and can end with 1, the code the chapters give for findings, though nothing was checked; tell your agent to read that check as not run, and install Python as the README says; it is not cured yet.
- Leaving: the uninstall script prints its steps in Windows PowerShell's words. On a Windows 11 test machine, 23 of the 25 lines it printed for a folder copy were typed as printed and did what they say; the test that reads those lines has passed on a Windows 11 test machine whose account may make links, on Python 3.9 and 3.14. The other two run Python; they were tried once on a Windows 10 test laptop with python.org's Python installed for one account: `py -3` answered either way, and `python` only when the installer was told to put Python on the PATH. Not seen on Windows: a skill folder that holds links. If yours has some, take the links out before you uninstall. Known limit: a copy in a folder OneDrive keeps; its steps stand under this list.
- The chapters' by-hand steps: each one that names `grep`, which Windows does not have, has a PowerShell step beside it.
- A script's output through a pipe is UTF-8 on Windows too.
- Running the playbook inside Claude Code there was seen in our own tests only: three small builds on one Windows 11 laptop, each built what was asked for. Not tried: Windows 10. Two of the three left a small file or folder of the agent's own in the temporary folder.
- What the tests have not checked on Windows: the eval runners, maintainer tools that run on a Linux guest only, not a person's road; and checks that cannot exist there: a file name that is not UTF-8, and the private-text check; and checks a test machine may refuse: a read the account cannot take away, a code page that is not UTF-8, a link the account may not make, a link that cannot be read through, and a program the home guard looks for. Each such test is skipped on Windows by name, with its reason.

## Leaving by hand, and a copy that OneDrive keeps

If this copy sits in a folder OneDrive keeps (on Windows 11 it often keeps Desktop and Documents), uninstall may stop and print no step. Meanwhile, take the copy away by hand, in the copy's folder. The same steps serve where Python is not there:

1. Look first: if `scripts/__pycache__` or any folder of the copy is itself a link or shortcut, delete only the link, never what is in it.
2. Delete the files this version ships. The files: `SKILL.md`, `assets/BUILDER-BRIEF.md`, `assets/GAUNTLET-PROMPT.md`, `assets/READTHROUGH-PROMPT.md`, `assets/SCAN-TEMPLATE.md`, `assets/STRAND-TEMPLATE.md`, `references/build.md`, `references/encode.md`, `references/examples/non-code-strand.md`, `references/field-lessons.md`, `references/replicate.md`, `references/verify-repair.md`, `scripts/codon_check.py`, `scripts/scan_check.py`, `scripts/skill_check.py`, `scripts/uninstall.py`, `scripts/version.py`, `scripts/wording_check.py`.
3. Delete the files in `scripts/__pycache__` whose names start with one of its scripts' names and a dot (Python's copies of them).
4. Delete each of its folders once it is empty.

Any other file there is not this version's, and it stays yours. OneDrive's own help says that a file deleted in a folder it keeps is deleted on the OneDrive website too.

The folder windstorm-helix-protocol that the install lines made stays where you typed them. The install put nothing of yours in it; look inside, then delete it if you want.
