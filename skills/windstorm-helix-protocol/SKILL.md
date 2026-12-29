---
name: windstorm-helix-protocol
description: 'Playbook for building something large and complex from scratch with AI agents: a software platform, an internal tool, a plugin, a game, a film or documentary, a book, or a business launch. Use when the user says "Initiate Helix Protocol", or wants to build something with many parts that will take more than one session, wants a real plan before anyone writes code, wants cheap models or several agents to do the building, or worries the project will drift or rot as it grows. It writes a DNA Strand Master Plan of small testable codons, builds each gene in a fresh builder session, checks the build against the plan, and keeps the human in charge of what to want, what to keep and what to trust. Read this skill before answering such a request, even when the user did not name the protocol: it decides whether to offer the protocol and gives the exact offer. Not for small fixes, single-file changes, one-off scripts, or questions about biology, quality methods or planning tools.'
license: Apache-2.0
metadata:
  version: "0.5.1"
---

# Windstorm Helix Protocol

Helix Protocol builds a complex thing in small, checked steps. The person stays in charge of three calls: what to want, which option to keep, and how far to trust an agent.

## When to use it

Use it when the job is big enough that one long chat would lose the thread. Examples are a platform, a tool, a plugin, a film, a book or a business. Each one has many parts that must agree with each other.

Do not use it for a small fix, a one-line change or a quick question. Do those directly, unless the person names the protocol.

## Starting

Start when the person says "Initiate Helix Protocol", or asks for the protocol by name.

The DNA Strand Master Plan is the plan itself. It is `DNA-STRAND-MASTER-PLAN.md` at the project root.

The standard for that plan is Grant Whitmer's:

> "A DNA strand master plan: so well thought out, so well delineated, that even the dumbest five-billion-parameter ribosome LLM can't screw it up."

The protocol writes its work in the `helix/` folder of the project. These are the workspace files:

- `helix/want.md` holds the want.
- `helix/trust.md` holds how far an agent may go alone.
- `helix/decisions.md` holds the choices the person kept.
- `helix/summary.md` holds the short summary.
- `helix/readthrough.md` holds the cheap-model read-through's items, one row each, with one action per row: fixed, defined, narrowed or open question.
- `helix/transcripts/` holds the working copies given to builders.
- `helix/proofs/` holds the proofs.
- `helix/ribosome-log/` holds the builder logs.
- `helix/scan.md` holds the scan of the build against the plan.
- `helix/gauntlet.md` holds the attacks on the build.
- `helix/NOT-VERIFIED.md` lists what could not be checked.
- `helix/roles.md` lists the roles.
- `helix/handoff.md` is the letter for the next session.

The `helix/` folder is kept out of version control by default, because `want.md` and `decisions.md` hold the person's own words. `DNA-STRAND-MASTER-PLAN.md` is committed. The person may choose to commit `helix/` to a repository that stays private.

The agent never pushes `helix/` to a public repository unless the person asks for that by name. A general instruction, such as "commit everything" or "make the repo public", does not count as asking by name: the agent asks first.

Before it offers the protocol, and only then, the agent checks the size of the work. The work passes the size gate when it has two or more genes, meaning two or more distinct user-visible capabilities, or when it will not fit in one session: more than 20 files to create or change, or more than a day of a person's work. If it does not pass, the agent makes no offer and does the work as usual.

When the person named the protocol, the size gate is not applied: the full protocol runs, however small the work is. The agent never asks whether to build without it. If the work is small, one sentence says so, as information, never as a question and never with a default. If the person then says by themselves to just build it, that holds.

If the size gate passes and the person has not named the protocol, the agent says this once, in one line, and then waits:

> Windstorm Helix Protocol 0.5.1. This looks like a Helix-sized build. Initiate Helix Protocol?

If the person says no, the agent does not offer again in that conversation, unless the person names the protocol.

The protocol's first message to the person comes before any other tool call after the skill loads: say it as text first, then read, write or run anything. Its first line is exactly `Windstorm Helix Protocol 0.5.1.`, as the offer's is. Nothing comes before it: not a status note, not a word about a step that was blocked, and not what a look at the folder found. A session may keep running the text it loaded before an update, so this line is how the person sees which version is running.

When the person named the protocol, what the first message holds on the next lines depends on how it starts:

- The person named the protocol and gave no want: the question what they want.
- The person's message already holds the want: the restatement of it, then the question whether it is right.
- The person says a plan or `helix/` is there, or the agent must look to know: the line below, and nothing else.

> Windstorm Helix Protocol 0.5.1. I look at what this project holds now, then say what I found.

In that start the line is said first, then the agent looks. It decides by what is there now, not by what it remembers. It reads `helix/handoff.md` if there is one, and no write and no build comes before that read. Its next message names the next codon it found and asks before going on. A `helix/` folder made by an older version is read, never rewritten unless the person asks.

Nothing in the first message needs a read, a check or a look. Those come after it.

The want comes before any plan. The agent writes `helix/want.md` after the person answers whether the restatement is right, never before: their words, unedited, then the restatement as confirmed (see Want first in Conduct). No plan is written until the person confirms the restatement. That is checkpoint CP1.

While following the protocol, the agent does not look into the person's keys, ssh folder or saved logins. It reaches an outside service only where a codon or the person names it.

After the protocol's first message and before its first write into `helix/`, the agent checks what it can know beforehand: that the project folder can be written, whether `helix/` is a folder, is absent, or could not be read, and that the plan, if there is one, can be read. A look that says only whether `helix/` is there answers no where it could not be read too, so the agent lists it and reads the error. If `helix/` could not be read, it stops having made nothing and tells the person the path and that it could not be read. If another check fails, it stops having made nothing and says the one next step. If a write fails after the first one, it names what it left in `helix/`.

## Principles

Each principle is modeled on something cells really do, and each one is a rule for agents.

- **A recipe run by capable cells.** (P1) Cells run a genome as a recipe, not a scale drawing. The builder is a capable model constrained by the plan, not a literal machine. Plan so that its judgement is never needed, then check anyway.
- **The master stays home.** (P2) DNA stays in the nucleus. The ribosome reads a messenger RNA copy of one gene. Never give a builder the whole plan. Give it one gene's codons and only the interfaces it needs. Change the master only through a plan change.
- **Cheap builders that check themselves.** (P3) A ribosome proofreads every codon, yet still errs sometimes. It errs about once per 1,000 to 10,000 codons. So each builder runs the proof for every codon it builds, and an independent check follows. Size the builder to the plan, not to the task's prestige.
- **Size the unit to the error rate.** (P4) A longer genome needs more accurate copying. A cheaper builder gets smaller codons. A codon is one testable claim with its own proof.
- **Layers of checking multiply.** (P5) DNA copying stays under one error per billion bases. Three layers do this: base selection, proofreading and mismatch repair. Stack independent checks: lint the plan, prove each codon, scan the build against the plan. The builder is never the only checker of its own work.
- **Checkpoints before division.** (P6) A cell halts at its checkpoints when it finds damage. Nothing ships, merges or fans out until its checkpoint passes. A checkpoint has a named condition, not a feeling.
- **Faulty copies are destroyed, not patched.** (P7) Cells degrade faulty messages and misfolded proteins. Never patch a build outside the plan. Fix a plan fault in the plan first, then rebuild. This is the Andon Cord: stop the line and fix the instruction at its root. Work too tangled to fix is archived and regrown from the plan. This is the Cull.
- **Repair is not selection.** (P8) Repair corrects a copy against a template. Here the plan is the template. Choosing among options is selection, and the person's taste makes that choice.
- **Divide before you outgrow.** (P9) A cell divides before it outgrows what its surface can feed. Split the work before the context fills. Name the split: mitosis makes identical copies of a worker, and differentiation splits work by job from one shared plan. Each split declares its interfaces.
- **One genome, declared differences.** (P10) Nearly every cell in a body carries the same genome. Every agent reads one plan at one version. Cells differ in which genes they express, so each agent's differences are written down. Measure drift between copies.
- **The germline outlives the body.** (P11) The germline outlives each organism. The plan and the handoff letters outlive every session. Lessons from each build go back into the plan through a plan change.
- **The human conducts.** (P12) Ours, not life's. Three calls are never delegated: what to want, which option to keep, and how far to trust an agent. The protocol asks and waits. Asks go to Pitboard, the skill that lists every open ask, when it is installed. Otherwise they go straight to the person.

## The five phases

**Conduct.** The person sets the want and confirms it. The person also makes the three calls named in the section "Calls only the human makes". Conduct is written in this file, so it has no separate chapter.

**Encode.** The want becomes the DNA Strand Master Plan: small codons, each with its proof. The chapter is [Encode](references/encode.md).

**Build.** Each builder is a ribosome. It reads one gene's transcript, a working copy like a messenger RNA, and never the master. It builds that gene's codons, running each proof. The chapter is [Build](references/build.md).

**Verify and Repair.** The build is scanned against the plan and attacked before release. Faults are repaired against the plan, never outside it. The chapter is [Verify and Repair](references/verify-repair.md).

**Replicate.** Work is split when the context fills, and every copy stays on one plan version. The chapter is [Replicate](references/replicate.md).

**Field lessons.** What real machines taught builds of this family, one short paragraph each, with its source. The chapter is [Field lessons](references/field-lessons.md).

### From one chapter to the next

When a phase begins, the agent opens that phase's chapter, reads all of it and follows it. It never goes on from memory, however small the job looks.

- **The person confirms the want (CP1):** ask the question round, then open [Encode](references/encode.md).
- **The person says go (CP2):** open [Build](references/build.md). A fresh builder makes the thing, not the agent that wrote the plan.
- **Every codon's proof has passed, but for a look only the person can take (CP3):** open [Verify and Repair](references/verify-repair.md) at once, with no message to the person in between.
- **The scan and the Gauntlet are closed (CP4):** tell the person that it is finished, how to use it, and what was not verified. While a look only the person can take is open, say "built; these N looks are yours" and name each one, never "finished" or "proven".

Before CP4 the agent does not call the work finished. It says which step it is at and what is still to come.

## Conduct

The person decides what to build, which option to keep, and how far to trust an agent. These three calls are the human's own: what to want, which option to keep (taste), and how far to trust an agent (the frontier). The section "Calls only the human makes" below lists them.

### Want first

The want comes before any plan. `helix/want.md` holds the person's own words, unedited. Under those words, the agent writes its restatement in one paragraph. The agent asks the person to confirm the restatement, and writes the file once they answer. No plan is written until the person confirms it.

### The question round

Before the strand is encoded, the agent asks about these five things, in its own words:

- What would success take?
- What would kill the project?
- What is missing?
- What has not been feared yet?
- Which question should have been asked?

The round stops when one round adds no new gene and no new not-goal, or when the person says stop.

### How an ask looks

Every ask to the person is one question. It lists the options, the agent's default, and what happens without an answer. Without an answer, nothing proceeds on that decision. The default is only a recommendation: it is never applied because the person was silent. Example:

> Which storage should the build keep? Options: (a) SQLite, (b) Postgres. Default: (a) SQLite. Without an answer, nothing proceeds on that decision.

### Where an ask goes

If the Windstorm Pit Board skill (Pitboard) is installed, the agent raises the ask through it, as that skill's own instructions say. If it is not installed, the agent asks in the conversation.

### The frontier map

`helix/trust.md` lists what the agent may do without asking, one line per entry:

```
YYYY-MM-DD <what the agent may do alone> evidence: <a past run, a file, or the person's own words>
```

Only the person adds an entry. Anything not in `helix/trust.md` is asked first. Deploys, deletes, spending and messages to other people are always asked unless `helix/trust.md` names them.

### Taste

When a choice is a matter of taste, the agent offers at least two candidates and asks the person to keep or kill each one. Each choice goes into `helix/decisions.md`, with who chose it and why.

### The conductor's go

Before any build, the agent writes `helix/summary.md`, at most 60 lines. It gives each gene in one line, then the not-goals. The agent asks the person to read it and say go. The agent builds nothing until the person says go, unless `helix/trust.md` holds a dated entry that grants the agent the CP2 go (see Checkpoints).

When the person says go, the agent's next act is to open [Build](references/build.md) and follow it.

### Who conducts

The conducting session runs on the strongest model available, and cheap models build.

## Checkpoints

A checkpoint is a named condition. The protocol does not go on until its checkpoint passes.

| Checkpoint | Where | Pass when |
|---|---|---|
| CP1 | End of Conduct | The person confirms the want. |
| CP2 | End of Encode | The codon check passes ([Encode](references/encode.md) gives its command). Each read-through question is answered, or marked as an ASSUMES open question. The conductor gives the go. |
| CP3 | End of Build | Every codon's proof has passed. A look only the person can take waits for the end. |
| CP4 | End of Verify and Repair | Each scan row is built, or listed as not verified. Each Gauntlet finding is closed. |
| CP5 | Before any split | The interfaces are declared. |

## Calls only the human makes

- **What to want.** The person decides what the build is for.
- **Which option to keep.** The person's taste picks one option and kills the others.
- **How far to trust an agent.** The person's frontier sets what an agent may do alone.

When the protocol needs one of these calls, it asks and waits. Asks go to Pitboard when it is installed. Otherwise they go straight to the person.

## Without scripts

The skill folder may include Python checks. The checks are help, not requirements. Nothing breaks if they do not run.

Where Python cannot run, the agent does each check by hand. Each phase's chapter has a "By hand" section that says how.

## Leaving

When the person asks to take the skill off, run its line from any folder and give them what it prints, whole. It changes nothing: it prints the steps for the person to take. `<skill folder>` is the folder holding this file. On Linux and macOS:

    python3 <skill folder>/scripts/uninstall.py

PowerShell on Windows:

    $env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python <skill folder>/scripts/uninstall.py

Git Bash on Windows:

    PYTHON_MANAGER_AUTOMATIC_INSTALL=0 python <skill folder>/scripts/uninstall.py

The setting keeps the Python install manager from installing a Python.

On Windows, when it answers "Python was not found", only the Store's alias answered and the line did not run: open no Store, and take the skill's folder away by hand, as the README says. If `py` is there, first try `py -3` for `python`.

What the playbook made stays the person's: `helix/` and `DNA-STRAND-MASTER-PLAN.md` in each project. Never delete them, and never offer to, unless the person asks for that in their own words.
