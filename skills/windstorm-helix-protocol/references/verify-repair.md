# Verify and Repair

This chapter is about natural selection, done right. A build is checked against the strand. Faulty copies are repaired, not chosen. The checkpoint before anything ships is the Gauntlet. The choice among valid options is the human's taste.

**Opens when** every codon's proof has passed, but for a look only the person can take (CP3). **Ends when** the scan and the Gauntlet are closed (CP4). **Then** tell the person that it is finished, how to use it, and what was not verified. While a look only the person can take is open, say "built; these N looks are yours" and name each one, never "finished" or "proven".

The lessons real machines taught are in [Field lessons](field-lessons.md).

The chapter is modeled on how life builds. It is not biology, and it claims no natural law.

## Repair is not selection

Repair corrects a copy against its template. The template is the strand. A copy that does not match the strand is wrong, and the fix is to make it match.

Selection picks among variants. It needs a selector. When two builds are both valid, neither is wrong. Choosing one is a taste call, and the human makes it.

So the agent never uses repair to decide between two valid options. If two answers both pass the strand, the agent stops and asks the person which one to keep. It does not pick one and call it a repair.

## The Helix Scan

The scan checks the build against the strand. It is written to `helix/scan.md`. The template is `assets/SCAN-TEMPLATE.md`.

The scan has one row per live codon, with these columns, in this order:

- ID
- Feature
- Backend
- Frontend
- Usable?
- Fold

Each cell from Backend to Fold holds one mark:

- built
- partial
- missing
- unable to verify

A cell reads the mark alone, or the mark, a colon and evidence, like this: `built: ran it and it passed`.

Fold judges the feel. For code, Fold is how the thing is to use. For non-code work, Fold is how it reads to its audience.

A non-code build puts a dash in Backend and Frontend. Those two cells take a dash and nothing else. Usable? and Fold never take a dash.

The scan never has a numeric score. No percentages, no fractions such as "7 of 9", and no ratings. A row is either built or not built, and the marks say why.

### Usable? needs a live check

Usable? is the only cell that proves the thing works. It is checked against the live thing, not against the code.

The agent makes this check itself: it runs the program, or opens the page and presses what the person would press. For a page, look for a browser on this computer by name, such as Chrome, Chromium, Edge or Firefox, and run it without a window, on a new, empty profile folder, never on the person's own. The new profile folder of a browser check stands in this computer's temporary folder, and you delete it after the check. Never say there is none without having looked. On a new profile, Chrome, Chromium and Edge fetch tens of megabytes for themselves at every start; these switches turn most of that off: `--disable-component-update --disable-background-networking --disable-sync --disable-default-apps --disable-extensions --disable-domain-reliability --disable-client-side-phishing-detection`. Only what the agent cannot do is left as a look for the person.

If Usable? is built, partial or missing, it must read:

`<mark>: <check run against the live thing> @ <YYYY-MM-DDTHH:MMZ>`

The time is in UTC, with the letter Z at the end. For example: `built: ran the install on a clean machine @ 2026-11-17T20:10Z`.

Code that looks right is not the live system. Without a live check and its time, Usable? is "unable to verify". Never write built in Usable? from reading code alone.

### A row counts as built only when every mark is built

Look at each marked cell in the row: Backend, Frontend, Usable? and Fold. Skip the dashes. The row counts as built only when every marked cell is built.

If any marked cell is partial, missing or unable to verify, the row is not built. The scan check reports the row as not built, with the cells that hold it back.

### The scan check

The scan check reads `helix/scan.md` against the strand: one row per live codon, each cell's mark, the time on each Usable? cell, and whether each row counts as built. Run it from the project's folder, where `<skill folder>` is the folder that holds `SKILL.md`. On Linux and macOS:

    python3 <skill folder>/scripts/scan_check.py helix/scan.md DNA-STRAND-MASTER-PLAN.md

On Windows, in PowerShell:

    $env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python <skill folder>/scripts/scan_check.py helix/scan.md DNA-STRAND-MASTER-PLAN.md

On Windows, in Git Bash:

    PYTHON_MANAGER_AUTOMATIC_INSTALL=0 python <skill folder>/scripts/scan_check.py helix/scan.md DNA-STRAND-MASTER-PLAN.md

Each Windows line sets `PYTHON_MANAGER_AUTOMATIC_INSTALL` to 0 first, in its own shell's form: where only the Python install manager is there and no Python, a `python` line without it installs a Python by itself. With it, the manager installs nothing, and the line does not run.

The check prints one line for each finding. It exits with 0 when there is none, 1 when there are findings, and 2 when a file cannot be read. It only reads files. The check did not run when, on Windows, it answers "Python was not found" (only the Store's alias answered), or when it ends with any code but 0, 1 or 2: it found neither findings nor none. Then open no Store, and use By hand below. Before By hand, if `python` answered "Python was not found" and `py` is there, type the same line once more with `py -3` in place of `python`, the setting kept: an installer can leave python.exe off PATH and `py` on it.

## The Not-verified list

Some rows cannot be checked yet. Every row with any cell marked "unable to verify" is listed in `helix/NOT-VERIFIED.md`. Each line has this form:

`- <ID>: <cells>`

The cells are the column names that hold "unable to verify", in table order, separated by commas. For example: `- G1.1: Fold`.

The list is copied from the scan. Do not write it by hand. Any release note includes this list in full, so the reader sees what was not checked.

## The Gauntlet

The Gauntlet is the checkpoint before division. Rival models attack the build before it is released. Source: *God Is a Vibe Coder*, ch. 10.

Before the checkpoint, at least two reviewers attack the build. Use reviewers from different model families where the person has access to them. If the person has access only to one family, use different models from that family, and say so in the file.

The first round begins with the thing itself: at least one reviewer uses it by hand, as the person would, for what they asked. Rare cases come after that, never before.

The first round is blind. Reviewers do not see each other's findings, and they do not see the builder's notes. The template is `assets/GAUNTLET-PROMPT.md`.

Each finding goes into `helix/gauntlet.md`, with one of two results:

- fixed, with the ID of the item it was fixed under
- rejected, with the reason

A must-fix finding means one of two things. Either an item's claim is false in the build, or a rule that must hold everywhere is broken. Other findings are notes.

A case that needs something already damaged is a note, unless on the plan's own road it loses the person's things, runs what nobody asked for, or tells them something false. The plan's own road is what the person asked for, used as the summary says.

The Gauntlet stops after a round with no new must-fix finding. A first round with no must-fix finding closes the Gauntlet. Nothing ships or fans out until it stops.

Three rounds are the most, not the goal. After a third round with a new must-fix finding, stop the rounds and ask the person one question, with the findings by round:

- finish now, with these findings named as known limits (what you suggest)
- go on
- cut the plan down
- rebuild

Do not offer to finish where a finding on the plan's own road loses the person's things, runs what nobody asked for, or tells them something false; say which finding it is, and suggest to go on. Nothing ships while the question waits.

## Someone else checks

The scan is done by a context that built none of the codons it scans. The builder never checks its own work alone. A builder's own proof is one layer. The scan is another layer, and it must come from a separate context.

## Andon Cord

Every fix names the item it fixes. A fault in the strand is fixed in the strand first. The strand change is its own commit, and the strand's plan owner approves it. Only then does the fix to the build follow.

A fault in the environment is different. A tool version or a machine that misbehaves is recorded as an environment fault. It does not change the strand.

The Andon Cord is named for the cord on a Toyota line. Anyone can pull it to stop the line and fix the instruction at its root. Source: *God Is a Vibe Coder*, ch. 10. The practice is Toyota's.

## Nothing outside named places

When a build installs on a person's computer, every program it starts counts as the build. The build may touch only a named place. A named place is the build's own folder. It is also exact keys or lines that the strand names in another file. Those are backed up first and restored on removal.

On a fresh machine, list the whole home, hidden files included. Each entry gets its name, size, time and hash. Take the list before setup, after a real run and after removal. Every difference is a named place. If a difference is not named, the build fails this check.

A listing of only the top level is not this proof. A bundled program can rewrite a file nobody named, deep in the home, and only the full list shows it.

## Installed is not running

A service or a job started before an update keeps running the code it started with. A session may keep its old skill text and hooks, so only its own output after its last start says which runs. So a registry row, a file on disk or a start time shows what is installed. It does not show what runs.

To see what runs, use only the running thing's own output. Read that output after its last start. A Usable? cell (G6.2) that names a running version cites that output.

Each read has three answers: seen that version, seen older, not yet readable, and the third never counts as the first. If the output cannot be read, the answer is not yet readable, and the cell says so.

## The Cull

When one item has failed three repair rounds, or a fix reaches outside its own files, the work is too tangled to patch. Then the work is archived and rebuilt from the strand.

The archive is a git tag named `archive/G<n>-<date>`, where G<n> is the gene. The rebuild must pass every proof the gene had. Source: *God Is a Vibe Coder*, ch. 10 and 12.

## Words in this chapter

- **Helix Scan**: one row per codon, plan against build, with live evidence. Each cell is built, partial, missing or unable to verify. Fold judges how it feels to use, after protein folding. A row is built only when every marked cell is. There are no numeric scores. Source: the Windstorm's build practice, Feb 2026.
- **Gauntlet**: rival models attack the build before release. It is the checkpoint before division. Source: *God Is a Vibe Coder*, ch. 10.
- **Andon Cord**: stop the line, and fix the instruction at its root. Source: *God Is a Vibe Coder*, ch. 10. The practice is Toyota's.
- **Cull**: archive tangled work and regrow it from the strand. Source: *God Is a Vibe Coder*, ch. 10 and 12.
- **Named place**: the build's own folder, or a key or line in another file that the strand names exactly, so the build may touch it. Source: the Windstorm's build practice, Nov 2026.
- **Running version**: the version the running thing reports in its own output, read after its last start. Source: the Windstorm's build practice, Nov 2026.

## By hand

Every check the scan script makes can be done by hand. Open each file and read it yourself. A file or folder you cannot open is never a pass: write it down as a fault.

**Scan table.** Open `helix/scan.md`. Find the table whose header is exactly `| ID | Feature | Backend | Frontend | Usable? | Fold |`. Check each row has six cells. Check each ID reads like G1.1. Check each Feature is not empty. Check each mark is one of the four words. Check Backend and Frontend may hold a dash, and Usable? and Fold may not. Any such fault is rule G6.1.

**Live check time.** For each Usable? cell marked built, partial or missing, check it reads `<mark>: <check> @ YYYY-MM-DDTHH:MMZ`. The month must be 01 to 12, the day 01 to 31, the hour 00 to 23, and the minute 00 to 59. If a check or a time is missing, the cell is wrong. That fault is rule G6.2.

**Numeric score.** Read the whole scan file, not only the table. Look for a percent sign, a fraction such as 7/9, or the words "out of" between two numbers. Any of these is a fault under rule G6.1. Fix the cell with words.

**Row verdict.** For each row, look at Backend, Frontend, Usable? and Fold. Skip dashes. If every other marked cell reads built, the row is built. If any reads partial, missing or unable to verify, the row is not built. A not-built row fails the check under rule G6.9.

**Not-verified list.** For each row with a cell marked unable to verify, `helix/NOT-VERIFIED.md` needs one line `- <ID>: <cells>`. The cells are the column names, in table order, joined by commas. Check no row is missing and no line lists a row that has no such cell. Check no ID is listed twice. Any such fault is rule G6.8.

**Roles.** Open `helix/roles.md`. Find the table with the columns Agent, Strand version and Differences. Read the version line at the top of the strand. Every row's Strand version must equal that version. Any row that differs is drift, under rule G7.4. Drift is measured, and the row is written down so the difference is seen.

**Rows match the plan.** Open `helix/scan.md` and the strand. Each codon in the strand that is not marked removed needs exactly one row in the scan table. Check no ID has two rows. Check no row names a codon that is missing from the strand or marked removed. Any such difference is a finding under rule G6.11.

### This skill's own files

Use these steps to check the skill folder itself, `skills/windstorm-helix-protocol/`.

**G2.1 Name and place.** Check that `SKILL.md` sits at the top of the skill folder. Its frontmatter `name` must equal the folder's name. Its `license` field must read `Apache-2.0`. Any difference is rule G2.1.

**G2.2 Description.** In the frontmatter, the `description` must be 1024 characters or fewer. It must contain the words `Initiate Helix Protocol`. It must name at least four of these kinds as whole words: platform, tool, plugin, film, book, business. It must say `not for small fixes`, in any case. Any miss is rule G2.2.

**G2.3 Length.** `SKILL.md` must have fewer than 500 lines. A longer file is rule G2.3.

**G2.4 Sections.** The level-2 headings of `SKILL.md`, in file order, must be: When to use it; Starting; Principles; The five phases; Conduct; Checkpoints; Calls only the human makes; Without scripts; Leaving. Any other list or order is rule G2.4.

**G2.5 Links.** Each relative link in `SKILL.md` must point to a file inside the skill folder, and that file must exist. The four chapters, `references/encode.md`, `references/build.md`, `references/verify-repair.md` and `references/replicate.md`, must each be linked and must exist. Any miss is rule G2.5.

**INV4 Works without Python.** For each script in `scripts/`, read its `CHECKS` tuple. Each rule ID in it must appear in a `By hand` section of a chapter in `references/`. A script with no `CHECKS` tuple, or an ID with no such step, is rule INV4.

**G10.21 Characters in the frontmatter.** Open SKILL.md in an editor that shows hidden characters. Between the two --- lines there must be no next-line character (U+0085), no line or paragraph separator (U+2028, U+2029), and no carriage return that is not followed by a line feed. Any of them is rule G10.21. A byte order mark (U+FEFF) as the file's first character is named too: the frontmatter is then not found.
