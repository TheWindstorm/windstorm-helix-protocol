# Replicate

This chapter covers how work is split when the context fills, and how every copy stays on one plan version.

The model is how cells divide. A cell divides before it outgrows what its surface can supply. Nearly every cell in a body carries the same genome and differs only in which genes it uses. Here, the strand and the handoff letter play the part that passes on: they outlive each session.

## When to split

Split when one of these signals appears:

- The context is more than 60% full at a pause.
- A file is over 800 lines.
- A gene has more than 15 codons.
- The strand has more than 12 genes.
- The queue holds more work than one session can clear in a day.

These limits are assumed values. They are not measured.

## Two kinds of split

Every split is named as one of two kinds.

- **Mitosis** makes more identical workers on the same transcripts. Each new worker gets the same work and reads the same strand version.
- **Differentiation** makes a new role from the same strand. The role's differences from the other roles are written down in the roles table.

## Interfaces first

Before a split, the interface between the parts is written into the strand as codons. The checkpoint before any split (CP5 in `SKILL.md`) needs the interfaces declared. A split with no declared interface does not start.

## One genome

Every agent works from one strand version. The roles table is `helix/roles.md`. It has three columns, in this order: Agent, Strand version, Differences. Each row is one agent. Its differences from the strand go in the last column. Write "none" when there are none.

A row drifts when its strand version is not the version on the strand's version line. To check the table, run the checker from the project's folder, where `<skill folder>` is the folder that holds `SKILL.md`. On Linux and macOS:

    python3 <skill folder>/scripts/scan_check.py helix/scan.md DNA-STRAND-MASTER-PLAN.md --roles helix/roles.md

On Windows, in PowerShell:

    $env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python <skill folder>/scripts/scan_check.py helix/scan.md DNA-STRAND-MASTER-PLAN.md --roles helix/roles.md

On Windows, in Git Bash:

    PYTHON_MANAGER_AUTOMATIC_INSTALL=0 python <skill folder>/scripts/scan_check.py helix/scan.md DNA-STRAND-MASTER-PLAN.md --roles helix/roles.md

Each Windows line sets `PYTHON_MANAGER_AUTOMATIC_INSTALL` to 0 first, in its own shell's form: where only the Python install manager is there and no Python, a `python` line without it installs a Python by itself. With it, the manager installs nothing, and the line does not run.

The checker reads the version from the strand. It prints one line for each finding, each drifted row among them. It exits with 0 when there is none, 1 when there are findings, and 2 when a file cannot be read. It only reads files. The check did not run when, on Windows, it answers "Python was not found" (only the Store's alias answered), or when it ends with any code but 0, 1 or 2: it found neither findings nor none. Then open no Store, and use By hand below. Before By hand, if `python` answered "Python was not found" and `py` is there, type the same line once more with `py -3` in place of `python`, the setting kept: an installer can leave python.exe off PATH and `py` on it.

## Handoff letter

Before a session ends or compacts, the session writes `helix/handoff.md`. It holds three things: where things stand, the open asks, and the next codon. When Windstorm Pit Stop is installed, its handoff is used instead.

The handoff letter's first line, and the plan's line after its version line, name the protocol version that last wrote them: `Written by Windstorm Helix Protocol X.Y.Z.` A project with neither was made by a version before 0.4.0, and is read as that.

## Check before dividing

No split happens before the Verify and Repair checkpoint (CP4 in `SKILL.md`) has passed for the part being split. That checkpoint needs each scan row built or listed as not verified, and each Gauntlet finding closed.

## By hand

Use this section when the checker cannot run. Its line checks the scan and the roles table, so do the steps of By hand in [Verify and Repair](verify-repair.md): the scan's steps, then Roles. Each row whose Strand version is not the version on the strand's version line is drift, under rule G7.4: write it down, one line for each row, with its agent and both versions.
