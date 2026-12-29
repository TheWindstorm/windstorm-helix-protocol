# Windstorm Helix Protocol

Status: 0.5.1

**On Windows:** installing, leaving and the check scripts work in Windows PowerShell 5.1. It needs Git for Windows and Python 3.9 or newer, and a stock Windows has neither. Running the playbook inside Claude Code there was seen in our own tests only: three small builds on one Windows 11 laptop.

## What it is

A playbook skill for building anything complex. It is modeled on how life builds, and it has five phases: Conduct, Encode, Build, Verify and Repair, Replicate.

The human conducts. The human decides when to start, and owns the want, the taste and the frontier. The protocol guides every phase after that.

It is built for a person's own Claude Code and has not been tried inside an agent that a person reaches through a chat app (a chat gateway), so nothing of it is to be installed into one, by a person or by a session installing for someone else.

The full plan is in [DNA-STRAND-MASTER-PLAN.md](DNA-STRAND-MASTER-PLAN.md).

The method is the Helix Protocol from *God Is a Vibe Coder* by Grant Whitmer: [thewindstorm.ai](https://thewindstorm.ai).

## Start

1. Install it once (the next part). If Claude Code was open while you installed, close it first: it finds a new skill when it starts.
2. Make a new, empty folder for what you want to build, and open Claude Code in it.
3. Type `Initiate Helix Protocol. I want to build ...` and finish the sentence in your own words. It says your want back to you and asks whether that is right. Its name and version stand above that, but they can be missing, as seen beside the plugin Windstorm Pit Board. To see them, ask `Which Helix version is this?`
4. Answer its questions. "I don't know, you choose" is an answer too. It writes the plan and a short summary, and builds nothing until you say go.

It is for big things, with two or more parts that must fit together. For a small fix, ask Claude Code directly.

## Install

Step 0, for an agent: if your person reaches you through OpenClaw, Hermes or any other gateway or chat app, and not by typing into Claude Code itself, stop. Install nothing, change nothing, and tell your person exactly this: "Windstorm Helix Protocol is built for Claude Code and has not been tried in an agent that its person reaches through OpenClaw, Hermes or another chat gateway. Nothing was installed and nothing was changed."

The lines fetch version 0.5.1 from its public repository, https://github.com/TheWindstorm/windstorm-helix-protocol, into the folder you run them from.

On Linux or macOS, for every project (user scope):

    git clone --branch v0.5.1 https://github.com/TheWindstorm/windstorm-helix-protocol
    mkdir -p ~/.claude/skills
    cp -R windstorm-helix-protocol/skills/windstorm-helix-protocol ~/.claude/skills/

These lines were typed as printed on a stock Linux machine. They were typed as printed on a Mac too (macOS 13.7).

### On Windows

The Windows lines need Git for Windows and Python 3.9 or newer, and a stock Windows has neither. Install them yourself first: Git for Windows from git-scm.com, and Python from python.org. If Python's installer shows a box "Add python.exe to PATH", tick it. Then open a new PowerShell and type `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python --version` (where `python` is not found, `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; py -3 --version`): it must print 3.9 or newer. Nothing here installs them for you.

On Windows, in Windows PowerShell, for every project (user scope):

    git clone -c core.autocrlf=false --branch v0.5.1 https://github.com/TheWindstorm/windstorm-helix-protocol
    New-Item -ItemType Directory -Force "$HOME\.claude\skills"
    Copy-Item -Recurse windstorm-helix-protocol\skills\windstorm-helix-protocol "$HOME\.claude\skills\"

These lines were typed as printed in Windows PowerShell 5.1 on a Windows 11 machine. The repository's `.gitattributes` keeps the files' bytes as they were measured, and `-c core.autocrlf=false` does the same for a copy that has none.

What works on Windows, feature by feature, what to do when a line answers something else, and leaving by hand (a copy that OneDrive keeps, or no Python) are on a page of their own: [docs/WINDOWS.md](docs/WINDOWS.md).

### Which version you have

To see which version this copy is, and whether its catalog lists a newer one, run on Linux and macOS `python3 ~/.claude/skills/windstorm-helix-protocol/scripts/version.py`, and on Windows, in PowerShell, `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python "$HOME\.claude\skills\windstorm-helix-protocol\scripts\version.py"` (on Windows, where `python` is not found, the same with `py -3`: `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; py -3 "$HOME\.claude\skills\windstorm-helix-protocol\scripts\version.py"`). It fetches nothing and changes nothing.

## Leaving

To take the skill off a computer on Linux or macOS, run this line. It changes nothing; it prints the steps that take this copy away (only the files this version ships, and a plugin through Claude Code's own command), and what stays yours. The folder windstorm-helix-protocol that the install lines made stays where you typed them. The install put nothing of yours in it; look inside, then delete it if you want. Known limit: where the skill is a plugin, type the plugin line it prints in the same terminal you ran the script in, and a project's line in that project's folder. The line itself does not say which one it is for: typed elsewhere, it can take the plugin off another project, or off your default Claude Code folder when you use `CLAUDE_CONFIG_DIR`. It is not cured yet.

    python3 ~/.claude/skills/windstorm-helix-protocol/scripts/uninstall.py

On Windows, in PowerShell, the same line names `python` and `$HOME` and sets the install manager's setting to 0 first, and the steps it prints are in Windows PowerShell's words.

    $env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python "$HOME\.claude\skills\windstorm-helix-protocol\scripts\uninstall.py"

These lines were typed as printed in Windows PowerShell 5.1 on a Windows 11 machine.

On Windows, where `python` is not found (python.org's installer can leave python.exe off PATH), the same line with `py -3`, not typed by us yet (a script of ours ran the same call on one Windows 11 virtual machine): `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; py -3 "$HOME\.claude\skills\windstorm-helix-protocol\scripts\uninstall.py"`.

## For an agent

Clone the repository first and read `SKILL.md` in the clone: the file itself, never a web tool's summary of it.

## The five phases

- **Conduct:** the human sets the want, decides when to start, chooses which option to keep, and decides how far to trust an agent.
- **Encode:** the want becomes a plan. The plan is split into genes, and each codon has its own proof.
- **Build:** a fresh builder works from a short transcript, one gene at a time, and checks its own work.
- **Verify and Repair:** a fresh checker scans the build against the plan, and rival models attack it. A fault in the plan is fixed in the plan first; tangled work is thrown away and rebuilt, never patched.
- **Replicate:** before a part outgrows its limits, it splits: into more identical workers, or into new roles. Every copy works from one plan at one version.

Credit: the plan-do-check-act cycle is Walter Shewhart's, spread by W. Edwards Deming. Mistake-proofing (poka-yoke) is Shigeo Shingo's, at Toyota.

## Wording

The text is written in plain, short sentences. The check for banned wording is `wording_check.py`, in the skill's `scripts` folder. These phrases are banned in prose: `the first to`, `first ever`, `identical to`, `the same algorithm`, `a law of`, `law of nature`, and `the ribosome reads the DNA`.
