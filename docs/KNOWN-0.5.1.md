# Known limits of 0.5.1

The ones that can cost you something are also on the release page.

## Known

- Known, leaving: where the skill is a plugin, type the plugin line it prints in the same terminal you ran the script in, and a project's line in that project's folder. The line itself does not say which one it is for: typed elsewhere, it can take the plugin off another project, or off your default Claude Code folder when you use `CLAUDE_CONFIG_DIR`. So since 0.4.0. The plugin can be installed again. It is not cured yet.
- Known, Windows: on an account with neither Python nor the Store's alias, PowerShell says that `python` "is not recognized" and can end with 1, the code the chapters give for findings, though nothing was checked; tell your agent to read that check as not run, and install Python from python.org. If its installer shows a box "Add python.exe to PATH", tick it. Then open a new PowerShell and type `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python --version`: it must print 3.9 or newer. What an agent makes of that 1 by itself was not seen. It is not cured yet.
- Known: `scan_check.py` reads the first scan table of `helix/scan.md`, up to its first blank line. A step of the plan whose row stands only further down is reported as having no row, and the check ends with 1, so a missing part is not passed. One case it does not see: the same step stands twice, first as built and again further down as missing; there it ends with 0. None of the thirteen scans that real builds wrote had this. It is not cured yet. Until then keep one table, with one row for each step.
- Known, Windows without Git: the first install line answers "The term 'git' is not recognized", and the last one "Cannot find path", which does not say Git. Install Git for Windows, open a new PowerShell and start again at the first line. If Git is installed and the first answer still comes, type `$env:Path += ';C:\Program Files\Git\cmd'` in that window first. Both answers were read in Windows PowerShell 5.1 on Windows 10, 2026-12-24.

- Known: after go, a small or middle model may stop and ask to have a repair of its own approved, though the repair changes nothing you asked for. Say yes, or: go on with the last chapter. Seen in three of four whole builds on 2026-12-24, two to five times each; the largest model did not stop.

- Known: the first answer can come without its line with name and version. Seen twice on Windows beside the plugin Windstorm Pit Board. It still says your want back and asks whether that is right. To see the version, ask: `Which Helix version is this?` It is not cured yet.

- Not seen on Windows: a skill folder that holds links. If yours has some, take the links out before you uninstall.
