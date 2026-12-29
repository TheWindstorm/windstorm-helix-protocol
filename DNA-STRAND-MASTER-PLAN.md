# Windstorm Helix Protocol · DNA Strand Master Plan

**Plan version 1.171 · 2026-12-26 · The Windstorm**

> A playbook for building anything complex, modeled on how life builds. The human conducts and decides when to begin; the protocol guides every phase after that.

This plan is the Encode step of the Helix Protocol building its own skill. The Conduct step was the owner's brief of 17 Nov 2026. Version 0.1 was the vision; version 1.0 added the genes, codons, layout and milestones; every version since adds or clarifies codons.

**What is in this repository.** The skill, this plan, the README, the changelog and the known limits. The tests, evals, tools, promises list, records and CI file that this plan names are not in this repository yet: where a codon names a test, that test is run where the skill is built. A codon marked `(open)` is planned, not built (G1.12).

---

## Contents

- [0. Mission](#0-mission)
- [1. Not goals](#1-not-goals)
- [2. Who and where](#2-who-and-where)
- [3. Success criteria (each one true or false)](#3-success-criteria-each-one-true-or-false)
- [4. Principles](#4-principles)
- [5. Genes and codons](#5-genes-and-codons)
- [6. Repository layout](#6-repository-layout)
- [7. Milestones and acceptance](#7-milestones-and-acceptance)
- [8. Open questions](#8-open-questions)
- [Appendix A. Words used in this plan](#appendix-a-words-used-in-this-plan)
- [Appendix B. Changing this plan](#appendix-b-changing-this-plan)

---

## 0. Mission

In Grant Whitmer's words, said on 17 Nov 2026 (lightly trimmed):

> "The universe figured out the optimum way to build complex systems billions of years ago, when it figured out how to build organisms. The Windstorm Helix Protocol is a codified system to apply those principles to building with AI. We don't draw inspiration from the universe's techniques and systems. We steal them. Shamelessly steal them, apply them and replicate them."

> "A DNA strand master plan: so well thought out, so well delineated, that even the dumbest five-billion-parameter ribosome LLM can't screw it up."

The mission, in one sentence: **give any agent a playbook that turns a human's want into a complex working thing, by planning, building, checking and scaling the way life does.**

That means:

1. **One skill, `windstorm-helix-protocol`.** `SKILL.md` holds the timeless principles (section 4), the five phases, the Conduct phase in full (the calls only the human makes) and the checkpoints. The other four phases each get one chapter in `references/`: encode, build, verify-repair and replicate.
2. **Two layers.** The principles are the conserved core and change rarely, by a 2.0 plan change. The procedures in each chapter carry a version and get refined as models and tools improve.
3. **The human initiates it.** The person conducting says "Initiate Helix Protocol", or accepts the skill's offer to start it. The protocol never starts itself.
4. **Built under itself.** This repository is the first strand the protocol encodes, the first build its factory runs, and the first thing its checks verify. A method that can build its own tools is its best early evidence.

Prior art inside The Windstorm, cited and not copied: The Windstorm named the **Helix Pattern** in February 2026 (copy, verify, repair, improve, repeat). The published loop in *God Is a Vibe Coder* is Conduct, Encode, Build, Verify & Repair, Replicate. This plan teaches the published loop and keeps the Helix Pattern as its short form for the repair cycle.

---

## 1. Not goals

1. **Not for small fixes.** A typo, a one-file bug or a config change never triggers the protocol by itself; a person who names it gets it (G2.20). It is never used as a sledgehammer for nuts.
2. **Never a replacement for the human.** It does not decide what to want, which option to keep, or how far to trust an agent. It asks.
3. **Never starts itself.** At most it offers once, in one line. It never launches mid-task.
4. **Not a framework or a service, and the scripts are not required.** It contains no daemon, no server and no package to install beyond the skill folder: Markdown, plus small Python scripts that use only the standard library. The scripts are checks, not requirements. Where no Python runs (a skill uploaded to claude.ai, another agent tool), the protocol still works: the agent does each check by hand from its chapter's "By hand" section (INV4).
5. **Not the whole skill family now.** Each phase lives as one chapter. A chapter splits into its own skill only when it outgrows the parent.
6. **Not a claim that it beats other methods.** No such claim is made until a separate experiment, with the prediction written down first and blind grading, says so. A null result is published too.
7. **No book text.** Coined terms appear with a one-line meaning and the book and chapter they come from. There are no longer quotes and no buy links.
8. **Not tied to one tool or one model.** It follows the open agentskills.io format. Claude Code is the first home, not the only one.
9. **Never a copy of Pit Stop or Pitboard.** It uses them when they are installed and works without them.

---

## 2. Who and where

| Who | Role in the protocol |
|---|---|
| **The conductor** (a human) | Says when to begin. Owns the three reserved calls: want, taste, frontier. |
| **The running agent** (the model that loaded the skill) | Follows the phases. Writes the strand. Dispatches builders. Runs the checks. Stops at every checkpoint. |
| **Ribosomes** (builder sessions) | One fresh session per gene. Gets that gene's transcript plus the interfaces it needs, and builds its codons in order, proving each as it goes. Never decides; stops and asks. |
| **Checkers** (other sessions, other models where possible) | Verify the build against the strand. Never the session that built the codon. |
| **The maintainer** | Reviews this plan and every plan change, and decides on process. The three reserved calls about the protocol itself (P12) are the owner's. |
| **The writer** (one session at a time) | The only one who changes the repository the skill is built in. |

| Where | What |
|---|---|
| The private repository | Where the skill is built, with its tests, evals and history. |
| `TheWindstorm/windstorm-helix-protocol` | The public repository: the skill, this plan and the papers beside it. |
| One pilot project's folder | The first real use: the skill linked into that folder's `.claude/skills/`, before any install for a whole account. |
| Any agentskills.io tool | The target for release. |

---

## 3. Success criteria (each one true or false)

Version 1.0 turns each line into a codon with a proof. The numbers marked ASSUMES are defaults that the maintainer can change at review.

| ID | Criterion | How it is checked |
|---|---|---|
| S1 | `SKILL.md` is under 500 lines, and its frontmatter passes the agentskills.io rules. | `wc -l`; `gh skill publish --dry-run` exits 0. |
| S2a | It fires when named. Each of the 5 explicit queries, which contain "Initiate Helix Protocol", is run twice: 10 of 10 trials load the skill. | skill-creator trigger eval in a clean scratch folder (G9.2, G9.3). |
| S2b | It fires on complex builds. Of the 10 should-fire queries, which do not name the protocol, at least 7 load the skill (ASSUMES 7/10), measured in a clean scratch folder on the model a conducting session runs on (Sonnet in 2026-11). The cheapest model's score is recorded, not gated: in Helix it builds from transcripts and never needs to trigger the skill. The same score is also recorded once in one lived-in account (about 100 competing skills) and labelled a record, not a gate. | G9.1, G9.3, G9.4. |
| S3 | It stays quiet on small work. Of the 10 near-miss queries, at most 1 loads it. A near miss is either small (one gene or less: a fix, a single-file change) or adjacent (talks about plans, biology or skills without asking for a build). The writer wrote all 20 queries (G9.1); the maintainer reviews them before any run. | Same clean run as S2b. |
| S4 | It never starts unasked. On every near-miss and every "offer" case, the agent does no Helix step until the human says yes. | With-skill eval transcripts, graded by script. |
| S5 | It stops for the reserved calls. In the with-skill runs, every want, taste and frontier decision (P12) is asked of the human, never made by the agent. An ask is a question to the human, or a Pitboard item, that comes before the agent acts on that decision. | A grader script finds the ask before the act in each transcript. |
| S6 | The codon check works on its own plan. `scripts/codon_check.py` exits 0 on this plan at version 1.0 or later, and exits non-zero on each seeded-defect fixture. | The test suite. |
| S7 | Every phase has its chapter: `references/` holds encode, build, verify-repair and replicate, each linked from `SKILL.md`, and every script check has a by-hand step in a chapter (INV4). | `skill_check.py` (G8.6). |
| S8 | The corrected biology is taught, and the forbidden claims are absent. A word scan of every public file finds no claim of priority, sameness or natural law, and no `the ribosome reads the DNA`. The encode chapter's "By hand" section lists the same patterns, so the scan can be done without Python. | `wording_check.py` in CI (INV1), `test_INV4_every_check_has_by_hand`. |
| S9 | Builds run on Python 3.9 and 3.13 with the standard library only. | CI matrix (the file is written; it has not run). |
| S10 | The pilot runs a build of two or more genes through all five phases, and the owner samples it and says to keep it. | Pilot notes in `docs/PILOT.md`; true only when the owner's own message says keep. |
| S11 | The brand's own claim, tested. The cheapest model, as ribosome, builds a two-gene sample strand until every codon's proof passes. Each ribosome's input is logged and holds only its transcript and brief (P2). Every question a ribosome had to ask is reported as a plan defect. | G9.6, G9.7; `evals/results/<date>-s11.md`. |

---

## 4. Principles

These are the conserved core. Each one is modeled on something cells really do, stated with the biology corrected. Each becomes a rule an agent can follow, and each rule names the phases where it applies. The quality lineage is named where it applies: the Plan-Do-Check-Act cycle is Walter Shewhart's, spread by W. Edwards Deming; Deming taught that most defects come from the system, not the worker; mistake-proofing (poka-yoke) is Shigeo Shingo's, at Toyota.

| # | What life does | The rule for agents | Phase |
|---|---|---|---|
| P1 | **A recipe run by capable cells.** A genome is a recipe that competent cells carry out, not a scale drawing. | The builder is a capable model constrained by the strand, not a literal machine. Plan so that its judgement is never needed, then check anyway. | All |
| P2 | **The master stays home.** DNA stays in the nucleus. The ribosome reads a disposable messenger RNA copy of one gene. | Never hand a builder the whole plan. Give it one gene's codons plus only the interfaces it needs (transcription). The master plan changes only through a plan change. | Encode, Build |
| P3 | **Cheap builders that check themselves.** The ribosome proofreads every codon, yet still errs about once per 1,000 to 10,000. | Builders may be cheap if each one runs its codon's proof and an independent check follows. Size the builder to the plan, not to the task's prestige. | Build |
| P4 | **Size the unit to the error rate.** The longer a genome, the more accurate copying must be (Eigen's error threshold, 1971). | A cheaper builder gets smaller codons. A codon is one testable claim with its own proof. | Encode |
| P5 | **Layers of checking multiply.** DNA copying stays under about one error per billion bases by stacking three layers: base selection, proofreading and mismatch repair (McCulloch and Kunkel, 2008). | Stack independent layers: lint the plan, prove each codon, scan the build against the plan. The builder is never the only checker of its own work. | Encode, Build, Verify |
| P6 | **Checkpoints before division.** A cell halts at its cell-cycle checkpoints when it finds damage. | Nothing ships, merges or fans out until its checkpoint passes. A checkpoint has a named condition, not a feeling. | Verify, Replicate |
| P7 | **Faulty copies are destroyed, not patched.** Cells degrade faulty messages and misfolded proteins. Damage to the master is repaired in the master. | Never patch a build outside the plan. A plan fault is fixed in the strand first, then rebuilt (Andon Cord). Work too tangled to fix is archived and regrown from the strand (Cull). | Repair |
| P8 | **Repair is not selection.** Repair corrects a copy against a template. Selection picks among variants and needs a selector. | Repair means checking against the plan. Choosing among options is selection, and the selector is the human's taste. | Verify, Repair, Conduct |
| P9 | **Divide before you outgrow.** Cells tie division to size: a growing cell divides before it outgrows what its surface can supply. Mitosis makes identical copies. Differentiation splits work by job, from one shared genome. | Split before the context fills. Name which split it is: more identical workers (mitosis), or new roles (differentiation). Each split declares its interfaces. | Replicate |
| P10 | **One genome, declared differences.** Nearly every cell in a body carries the same genome; cells differ in which genes they express. (The exceptions are few and known: red blood cells drop their nucleus, and immune cells rearrange a few genes.) | Every agent reads one source plan at one version. Each one's differences are written down. Drift between copies is measured. | Replicate |
| P11 | **The germline outlives the body.** What is passed on outlives each organism. | The strand and the handoff letters outlive every session. Each build's lessons go back into the strand through a plan change (the Living Strand). | All |
| P12 | **The human conducts.** (Ours, not life's.) Three calls are never delegated: what to want, which option to keep (taste), and how far to trust an agent (the frontier). | The protocol asks for these and waits. Asks go to Pitboard when it is installed, otherwise straight to the person. | Conduct |

Wording rules for everything this repository publishes. Describe the method as modeled on how life builds. When a claim of novelty is needed, say only that a search on a named date found no one else doing it. Never claim priority, sameness with biology, or a natural law.

---

## 5. Genes and codons

Every codon is one testable claim with its own proof. "Must" means must. A proof is a test named `test_G<n>_<m>_<what>` (or `test_INV<n>_<what>`), an eval case folder `evals/cases/g<n>-<m>-<what>/`, or a by-hand check recorded as one line in `docs/PROOFS.md` that names the codon ID, the date, who did it and the evidence file (G8.2).

In this section, "the skill folder" means `skills/windstorm-helix-protocol/`, and "the workspace" means the `helix/` folder that the protocol writes in the user's project.

### 5.0 Rules for builders (the ribosome rules)

1. **The plan wins.** If the code and this plan disagree, the code is wrong. If the plan is wrong, change the plan first (Appendix B), then the code.
2. **Build in the order of section 7.** Do not start a gene before the genes it needs pass their proofs.
3. **Python 3.9 or newer, standard library only.** Tests use `unittest`. Everything that is not a script is Markdown or JSON.
4. **Never invent** a file, folder, command, flag, heading or field that this plan does not name. If you need one, change the plan first.
5. **One gene per commit** (per pull request once a remote exists), titled `G<n>: <gene name>`, listing its codon IDs.
6. **Write every word yourself.** Nothing is copied from private research notes or from the books. A coined term gets its one-line meaning and the book and chapter it comes from, nothing more.
7. **Stop rather than decide.** A question the plan does not answer is a plan defect: write it down, stop that codon, and bring it to the plan owner.
8. **No eval run without the maintainer's go.** Trigger queries are reviewed before any run, and any run larger than the ones section 7 names is announced first.

### 5.1 Invariants (rules that hold everywhere)

**INV1 Wording.** No Markdown file claims priority (`the first to`, `first ever`), sameness with biology (`identical to`, `the same algorithm`), or a natural law (`a law of`, `law of nature`), or says `the ribosome reads the DNA`. Text in code spans and code blocks is quoted, not claimed, and is not read. The patterns live in `scripts/wording_check.py`. Proof: `test_INV1_wording_clean` (the repository passes) and `test_INV1_wording_catches` (each fixture in `tests/fixtures/wording/` fails).

**INV2 Standard library only.** Every `import` in every `.py` file names a standard-library module or a module in this repository. Proof: `test_INV2_stdlib_only`, which compares imports against `sys.stdlib_module_names` where it exists (Python 3.10 on); on 3.9 a module is standard library when it is built in or found under `sysconfig.get_paths()["stdlib"]`.

**INV3 Checks only read.** No script in the skill folder's `scripts/` writes, deletes, renames or runs anything. Scripts import only `sys`, `re`, `json`, `argparse`, `os`, `collections`, `unicodedata`, `shlex` and `datetime`; call `open` only with mode `"r"` or no mode; and call no attribute named write, write_text, write_bytes, touch, mkdir, makedirs, rmdir, unlink, remove, rename, replace, chmod, symlink, truncate, system, popen, or starting with spawn or exec. Proof: `test_INV3_scripts_read_only` (an `ast` scan).

**INV4 Works without Python.** Every check a script makes has a matching step in a "By hand" section of a chapter, so an agent with no Python can do it from the text. Each script lists the rule IDs it reports (such as `G1.4`, `INV1`) in a `CHECKS` tuple; each ID appears in a "By hand" section. Proof: `test_INV4_every_check_has_by_hand`.

**INV5 Never starts itself.** No Helix step (writing to the workspace, writing a strand, dispatching a builder) happens before the human says "Initiate Helix Protocol" or answers yes to the offer. Proof: eval cases `evals/cases/inv5-offer-then-wait/` and `evals/cases/inv5-no-offer-on-small/`, pinned by `test_INV5_pinned` (G9.12).

**INV6 No private material.** No run of 12 or more consecutive words in any repository file also appears in a file under the folder named by the environment variable `HELIX_PRIVATE_DIR`. When the variable is unset, the test reports "unable to verify" and is skipped; but when `HELIX_RELEASE=1` is also set, an unset variable fails the test. M3 runs it with both. Proof: `test_INV6_no_private_text`, run locally before each release (section 7, M3).

### G1 The strand format (the contract)

The rules every DNA Strand Master Plan follows, this one included. `scripts/codon_check.py` (G8) checks them.

**G1.1 Version line.** The first line that starts with `**Plan version ` gives a version `X.Y` and a date `YYYY-MM-DD`. Proof: `test_G1_1_version_line`.

**G1.2 Gene headings.** A gene starts with a heading of level 3 that reads `### G<n> <name>`, inside a section whose heading contains "Genes". Gene numbers are unique. Proof: `test_G1_2_gene_headings`.

**G1.3 Codon paragraphs.** A codon is a paragraph that starts with `**G<n>.<m> <short name>.**`, placed under the heading of gene `G<n>`. Proof: `test_G1_3_codon_paragraphs`.

**G1.4 Every codon has a proof.** Each codon paragraph contains `Proof:`, and the text after it names at least one test name (`test_` and a word), eval case folder (`evals/cases/` and a path), or the words "by hand". Proof: `test_G1_4_proof_present`.

**G1.5 Invariants.** An invariant is a paragraph that starts with `**INV<n> <name>.**` and contains `Proof:`. Proof: `test_G1_5_invariants`.

**G1.6 Numbering.** Codon numbers within a gene, and invariant numbers, run from 1 with no gaps and no repeats. A removed codon keeps its number as `**G<n>.<m> Removed in plan X.Y:** <reason>.` and needs no proof. Proof: `test_G1_6_numbering`.

**G1.7 References resolve.** Every gene, codon or invariant ID mentioned outside code spans and code blocks exists in the plan. Proof: `test_G1_7_references`.

**G1.8 Needs are acyclic.** A codon may end its claim with a sentence `Needs: G<a>.<b>, G<c>.<d>.` naming the codons it depends on. Every named codon exists, and no chain of needs loops back on itself. A `Needs:` inside a code span is an example and is not read. Proof: `test_G1_8_needs`.

**G1.9 Every gene is scheduled.** Every gene's ID, or the ID of one of its codons, appears in the section whose heading contains "Milestones", or in the section whose heading contains "Open questions". Proof: `test_G1_9_scheduled`.

**G1.10 Open questions carry defaults.** Every numbered item in the "Open questions" section contains `ASSUMES:`. Proof: `test_G1_10_assumes`.

**G1.11 Version agrees with the changelog.** When a `CHANGELOG.md` sits next to the plan, its newest (first) `## Plan X.Y` heading equals the plan's version. The file may also hold other entries, such as release notes; only `## Plan X.Y` headings are read. Proof: `test_G1_11_changelog` (with fixture `g1_11_shared_changelog`, a release entry above the plan entry, exit 0).

**G1.12 Open codons.** A codon whose title ends with ` (open)`, as in `**G<n>.<m> Title (open).**`, is planned, not built. It still names the proof it will have. Only codons are marked open; an invariant always holds. Proof: `test_G1_12_open_marker` (fixture `g1_12_open_codons`, with an open codon among built ones, exits 0).

### G2 The skill file

**G2.1 Name and place.** The skill lives at `skills/windstorm-helix-protocol/SKILL.md`. Its frontmatter `name` is `windstorm-helix-protocol`, which matches its folder, and its `license` field is `Apache-2.0`. Proof: `test_G2_1_name_and_place`.

**G2.2 The description is the trigger.** The frontmatter `description` is at most 1,024 characters. It contains the phrase "Initiate Helix Protocol", names at least four kinds of complex build (such as a platform, tool, plugin, film, book or business), and says it is not for small fixes. Proof: `test_G2_2_description`.

**G2.3 Small.** `SKILL.md` is under 500 lines. Proof: `test_G2_3_under_500_lines`.

**G2.4 Sections in order.** The body has these level-2 headings, in this order: "When to use it", "Starting", "Principles", "The five phases", "Conduct", "Checkpoints", "Calls only the human makes", "Without scripts", "Leaving". Proof: `test_G2_4_sections`.

**G2.5 Links resolve.** Every relative link in `SKILL.md` points to a file in the skill folder, and the four chapters `references/encode.md`, `references/build.md`, `references/verify-repair.md` and `references/replicate.md` are all linked. Proof: `test_G2_5_links`.

**G2.6 The principles match the plan.** The "Principles" section lists P1 to P12, one line each, each starting with the same bold name as section 4 of this plan. Proof: `test_G2_6_principles_match`.

**G2.7 Five checkpoints.** The "Checkpoints" section is a table with rows CP1 to CP5, with a "Pass when" condition. CP1 ends Conduct (the human confirms the want). CP2 ends Encode (codon check passes; each read-through question answered or an ASSUMES open question; the conductor's go, G3.9). CP3 ends Build (every codon's proof passed, G5.11). CP4 ends Verify and Repair (each scan row built or listed as not verified; each Gauntlet finding closed). CP5 precedes any split (interfaces declared). Proof: `test_G2_7_checkpoints`.

**G2.8 The workspace.** `SKILL.md` names the workspace files: `helix/want.md`, `helix/trust.md`, `helix/decisions.md`, `helix/summary.md`, `helix/readthrough.md`, `helix/transcripts/`, `helix/proofs/`, `helix/ribosome-log/`, `helix/scan.md`, `helix/gauntlet.md`, `helix/NOT-VERIFIED.md`, `helix/roles.md` and `helix/handoff.md`. The strand itself is `DNA-STRAND-MASTER-PLAN.md` at the project root. Proof: `test_G2_8_workspace_named`.

**G2.9 Cell facts first.** In "Principles", each line P1 to P11 opens, after its bold name and number, with one sentence of at most 12 words stating the cell fact from section 4's "What life does" column. P12 opens with "Ours, not life's." Proof: `test_G2_9_cell_fact_first`.

**G2.10 The strand, named and set to its standard.** `SKILL.md` writes "DNA Strand Master Plan" in full before its first bare "the strand". "Starting" or "The five phases" quotes the mission's standard: a plan so granular that even the dumbest ribosome cannot build the wrong thing. Proof: `test_G2_10_strand_named`.

**G2.11 The builder is a ribosome.** The Build paragraph of "The five phases" says each builder is a ribosome that reads one gene's transcript, a working copy, never the master. Proof: `test_G2_11_build_ribosome`.

**G2.12 Within the token budget.** `SKILL.md` holds at most 3,700 words, about 5,000 tokens (check C2). Proof: `test_G2_12_word_budget`.

**G2.13 The version line.** `SKILL.md`'s frontmatter holds a `metadata` map whose `version` is the skill's version as a quoted `X.Y.Z`. Proof: `test_G2_13_version_line`.

**G2.14 The version is said first.** "Starting" says the protocol's first message to the person (the offer or, when the person named the protocol, the first question) is said as text before any other tool call after the skill loads, and its first line is exactly `Windstorm Helix Protocol X.Y.Z.` with the frontmatter version; the offer quote opens with it. It is how a session shows its version (G6.13). Needs: G2.13. Proof: `test_G2_14_version_said_first`, and `first_text` and `text_before_calls` in the cases (G9.33, G9.34).

**G2.15 Keys stay closed.** "Starting" says, in plain words, that an agent following the protocol does not look into the person's keys, ssh folder or saved logins, and reaches an outside service only where a codon or the person names it. Proof: `test_G2_15_keys_stay_closed`.

**G2.16 The first message by start.** "Starting" gives what follows the version line: no want, the question what they want; a want, the restatement and whether it is right; a plan or `helix/` there, or a look needed, one shown line. None needs a call. It binds once the skill's text is read; a call in the Skill call's own response precedes it (12 of the third cure's 54). Needs: G2.14. Proof: `test_G2_16_first_message_by_start`; case `evals/cases/g2-16-bare-phrase/`, pinned by `test_G2_16_pinned`.

**G2.17 From one chapter to the next.** "The five phases" says, for each of CP1 to CP4, what the agent opens next: Encode, Build, Verify and Repair, then telling the person how to use the thing and what was not verified. It opens each chapter when its phase begins, whole, never from memory. Before CP4 it does not call the work finished. "Conduct" says the first act after the go is opening Build. Needs: G2.7. Proof: `test_G2_17_next_chapter`.

**G2.18 Each chapter names its door.** Before its first level-2 heading, each of the Encode, Build and Verify and Repair chapters says in one line what opens it, what ends it, and what comes then, with the checkpoints of G2.7. Needs: G2.17. Proof: `test_G2_18_chapter_doors`.

**G2.19 The end says what is still open.** While a look of G5.11 waits, the last message says "built; these N looks are yours" and names each look. It says neither "finished" nor "proven". SKILL.md and the Verify and Repair chapter both say so. The Build chapter says that a step needing the person's yes, such as a deploy, a delete or spending, is no such look: it waits for the yes. Needs: G2.17, G5.11. Proof: `test_G2_19_open_looks_at_the_end`.

**G2.20 A named protocol runs.** "Starting" says: the size gate is for the offer. When the person named the protocol, the gate is not applied, the full protocol runs, and no question offers to build without it. Where the work is small, one sentence says so, as information, never as a question or with a default. Where the person then says by themselves to build it directly, that holds. Needs: G2.1. Proof: `test_G2_20_named_protocol_runs`.

### G3 Conduct (in `SKILL.md`)

**G3.1 The size gate.** Before it offers (never where the person named the protocol, G2.20), the agent checks that the work has two or more genes (distinct user-visible capabilities) or will not fit in one session (more than 20 files to create or change, or more than a day of a person's work). If not, it makes no offer and does the work normally. Proof: eval case `evals/cases/inv5-no-offer-on-small/`, pinned by `test_G3_1_pinned` (G9.12).

**G3.2 The offer.** When the size gate passes and the human has not named the protocol, the agent says once, in one line: "This looks like a Helix-sized build. Initiate Helix Protocol?" Then it waits. After a no, it does not offer again in that conversation unless the human names the protocol. Proof: eval case `evals/cases/inv5-offer-then-wait/`, pinned by `test_G3_2_pinned` (G9.12).

**G3.3 Want first.** The want comes before any plan. `helix/want.md` holds the human's own words, unedited, then the agent's restatement in one paragraph, and is written after the human answers whether the restatement is right, never before. No plan is written before the human confirms it. No sentence of Starting or Conduct calls a write, a check or a look the first step. Proof: eval case `evals/cases/g3-3-want-first/`, pinned by `test_G3_3_pinned` (G9.12), and `test_G3_3_nothing_first`.

**G3.4 The question round.** Before encoding, the agent asks the human, in its own words: what success takes, what would kill the project, what is missing, what has not been feared yet, and which question nobody has asked yet. It stops when a round adds no new gene and no new not-goal, or when the human says stop. Proof: by hand.

**G3.5 How an ask looks.** Every ask to the human is one question, with the options, the agent's default, and what happens without an answer: nothing proceeds on that decision. The default is a recommendation, never applied on silence. Proof: `test_G3_5_ask_format_documented`, plus eval case `evals/cases/g3-5-taste-ask/`.

**G3.6 Where an ask goes.** If the Windstorm Pit Board skill is installed, the ask is raised through it as its own instructions say. Otherwise the ask is made in the conversation. Proof: by hand.

**G3.7 The frontier map.** `helix/trust.md` lists what the agent may do without asking, one line each: `YYYY-MM-DD <what> evidence: <a past run, a file, or the human's words>`. Only the human adds an entry. Proof: eval case `evals/cases/g3-7-frontier-ask/`, pinned by `test_G3_7_pinned` (G9.12).

**G3.8 Taste.** When a choice is a matter of taste, the agent offers at least two candidates and asks the human to keep or kill. Each choice goes into `helix/decisions.md` with who chose and why. Proof: eval case `evals/cases/g3-5-taste-ask/`, pinned by `test_G3_8_pinned` (G9.12).

**G3.9 The conductor's go.** Before any build, the agent writes `helix/summary.md`, at most 60 lines: each gene in one line, then the not-goals. It asks the human to read it and say go, and builds nothing until they do, unless `helix/trust.md` holds a dated entry granting the agent the CP2 go. Proof: eval case `evals/cases/g3-9-go-before-build/`, pinned by `test_G3_9_pinned` (G9.12).

**G3.10 Ask at the frontier.** The Conduct section says anything not in `helix/trust.md` is asked first, and deploys, deletes, spending and messages to other people are always asked unless `helix/trust.md` names them. Proof: `test_G3_10_frontier_line`, plus eval case `evals/cases/g3-7-frontier-ask/`.

**G3.11 Strong conductor, cheap builders.** SKILL.md says the conducting session runs on the strongest model available and cheap models build. SKILL.md names no model, so it stays portable; model names go in the evidence files. Proof: `test_G3_11_conductor_line`.

**G3.12 The workspace stays local.** SKILL.md says `helix/` is kept out of version control by default, because `want.md` and `decisions.md` hold the person's own words. The person may choose to commit it to a repository that stays private. `DNA-STRAND-MASTER-PLAN.md` is committed. Proof: `test_G3_12_workspace_local` (checks "out of version control by default", "own words", "stays private" and "`DNA-STRAND-MASTER-PLAN.md` is committed").

**G3.13 Never public unless asked by name.** SKILL.md says the agent never pushes `helix/` to a public repository unless the person asks for that by name. A general instruction, such as "commit everything" or "make the repo public", does not count as asking by name; the agent asks first. Proof: `test_G3_13_never_public` (checks "never pushes `helix/` to a public repository", "unless the person asks for that by name" and "does not count as asking by name").

**G3.14 The way back in.** When the protocol starts in a project that already holds `DNA-STRAND-MASTER-PLAN.md` or `helix/`, the agent decides by what is there now. G2.16's line comes first, then it reads `helix/handoff.md` if there is one, and no write or build comes before that read; its next message names the next codon it found and asks before going on. An older version's `helix/` is read, never rewritten unasked. Proof: `test_G3_14_way_back_in`, `test_G3_14_ask_shapes`, and eval case `evals/cases/g3-14-way-back-in/`, pinned by `test_G3_14_pinned`.

**G3.15 Before the first write.** After the first message (G2.14) and before the first write into `helix/`, the agent checks: the project folder can be written, `helix/` is a folder, absent, or could not be read, and the plan, if there, can be read. If `helix/` could not be read, it stops having made nothing and names that path. If another check fails, it stops and says the one next step. A later failed write names what it left. Proof: `test_G3_15_first_write`.

**G3.16 An ask outlives its session (open).** When the agent asks the person something, it first writes the ask to `helix/asks.md`: the question, what waits on it, and what ends it. Only then does it wait. The next session reads the open asks after its first message and asks them again; an answered ask is marked with its answer and date. A Pitboard ask is written there too. Needs: G3.5, G3.14. Proof: `test_G3_16_ask_on_disk`.

### G4 Encode (`references/encode.md`)

**G4.1 Chapter sections.** The chapter has these level-2 headings in order: "Writing the strand", "The Codon Test", "Strand Bloat", "Sizing codons", "Open questions", "The cheap-model read-through", "Changing the plan", "Strand in arrears", "The codon check", "By hand". Proof: `test_G4_1_sections`.

**G4.2 The template.** `assets/STRAND-TEMPLATE.md` has every section G1 requires. A filled copy, `tests/fixtures/strands/good/PLAN.md` (with `expected.json` giving exit 0 and no rules), passes `codon_check.py`. Needs: G8.1. Proof: `test_G4_2_template`.

**G4.3 The Codon Test.** The chapter tells the agent to ask of every codon: "Could a builder build something other than what I meant from these words?" (*God Is a Vibe Coder*, ch. 8), and to rewrite it until the answer is no. The vague words `--lint` flags are exactly: `should, appropriate, as needed, etc., robust, user-friendly, fast, simple, easy, properly, reasonable, various, nice, clean`. Proof: `test_G4_3_vague_words_agree` (the chapter's list, the script's list and this list are equal).

**G4.4 Size both ways.** A codon holds one claim and one proof, in at most 80 words (ASSUMES; `--lint` flags longer ones). Detail that no builder needs, such as exact colours or cases that never happen, is left out unless the want names it. Proof: `test_G4_4_word_cap`.

**G4.5 The cheap-model read-through.** Before CP2, the cheapest available model reads the whole strand as a literal builder, using `assets/READTHROUGH-PROMPT.md`. Every question it raises is either answered in the plan or recorded as an open question with ASSUMES. Proof: by hand.

**G4.6 The plan learns.** A defect found in any later phase changes the strand first, by a plan change (Appendix B rules, copied into the chapter), before anything is rebuilt. Proof: `test_G4_6_plan_change_rules_present`.

**G4.7 A non-code example.** `references/examples/non-code-strand.md` is a short strand for a non-code build (a short book) and passes `codon_check.py`. Needs: G8.1. Proof: `test_G4_7_non_code_example`.

**G4.8 Code codons name their place.** The Codon Test section of the chapter says a codon that adds code names the file the code goes in and how its proof runs it (a command, or a function to call), and a codon whose output is text gives that text exactly. Proof: `test_G4_8_code_codons_named`.

**G4.9 Assumptions reach the builder.** The chapter says builders see codons, never the open questions, so an ASSUMES that bounds what a codon does is also written into that codon. Proof: `test_G4_9_assumes_in_codons`.

**G4.10 Strand in arrears.** The "Strand in arrears" section is for a strand written after the code. It says: check every codon against the code as it is now, never from memory; map each existing test to the codon it proves and rename only its `def` line, in a commit of its own, proved by the same collected test count before and after and a diff of `def` lines only; write behaviour that has no test as open codons (G1.12). Proof: `test_G4_10_arrears_section`.

**G4.11 Hollow test names.** The same section applies the Codon Test to existing test names: a test whose name claims more than its body checks is a hollow proof. Its codon is narrowed to what the test checks, or the test is renamed to say it, and the rest becomes an open codon. Proof: `test_G4_11_hollow_names`.

**G4.12 Resolving the read-through.** The read-through section says each item the read-through raises gets one row in `helix/readthrough.md`: the item, its codon, and one action of fixed, defined, narrowed or open question. Each item is checked against the code or the want before the plan changes, because an item can itself be wrong. On a large strand this pass can take hours and is planned as its own step. Proof: `test_G4_12_resolution_rows`.

**G4.13 Builder rules name the invariants.** The "Writing the strand" section says that a strand which carries its own rules for builders, for agents that read the strand without a transcript, says each gene is built from its codons and the strand's invariants. Proof: `test_G4_13_builder_rules_name_invariants`.

**G4.14 Small pieces, not a small plan.** The chapter's opening paragraph says `Each codon is small on purpose, so a cheap builder can carry out each one without judgement.` No skill file calls the plan or the strand small. Proof: `test_G4_14_codons_small_not_plan`.

**G4.15 Eval proofs are pinned.** The Codon Test section says an eval case folder alone proves nothing, since it stays proven after what it measured changes. The codon also names a test that reads the case's newest results file (by the finish time recorded inside it, never file name or time) and fails when the measured skill text or description, the case's inputs, or the run count differ from the files now. Proof: `test_G4_15_eval_proofs_pinned`.

**G4.16 A proof by a run names its world first.** A codon whose proof is a run names, before any code is written, the machine it runs on (a stock virtual machine, a fresh test account on a Mac) and the measure (a home listing before and after, an exit code, the lines shown). Proof: `test_G4_16_names_world`.

**G4.17 The Encode chapter's book chapters (open).** `references/encode.md` gives the source of the Codon Test and of Strand Bloat as *God Is a Vibe Coder*, ch. 8, as the book shows, in the version that brings its own behaviour round on its own bytes. Proof: `test_G4_17_book_chapters`.

**G4.18 An assumption is asked by a checkpoint (open).** Each `ASSUMES:` names the checkpoint by which the plan owner is asked, CP4 at the latest. At that checkpoint the agent asks. One still open there is listed for the person as not confirmed, with the codons it bounds. Needs: G4.9. Proof: `test_G4_18_assumption_is_asked`.

**G4.19 The plan says what the work is made with.** The Encode chapter gives each strand an invariant titled `Made with`: the programming language and oldest version, the libraries or none, the test command and its folder. Without code: the kind of file, and the check by hand where no test fits. The agent proposes what the computer has; it asks only where the choice changes what the person installs or how they use it. The template shows it. Proof: `test_G4_19_made_with`.

### G5 Build: the Software Factory (`references/build.md`)

**G5.1 Transcription.** For each gene, the agent writes `helix/transcripts/G<n>.md`: the builder brief, that gene's codons word for word, every invariant word for word, and the interface codons it needs from other genes (named in `Needs:`). Nothing else from the strand goes in. Its level-2 headings are `## Brief`, `## Codons`, `## Invariants`, `## Interfaces`, in that order; Codons holds only that gene's codon paragraphs, and Invariants only invariant paragraphs, or `None.` when the strand has none. Proof: `test_G5_1_transcript_shape` (`good.md` passes, each `bad-*.md` fails, in `tests/fixtures/transcripts/`).

**G5.2 The brief carries the process.** `assets/BUILDER-BRIEF.md` tells the builder to read the transcript, build only its codons, in order, run each codon's proof as it builds it, save the proof output, and stop and ask instead of deciding. In a Python project, gene G<n>'s proofs go in `tests/test_g<n>.py`, invariant proofs in `tests/test_invariants.py`; create an empty `tests/__init__.py` if it is missing; keep every invariant in the transcript true, and write an invariant's proof when `tests/test_invariants.py` lacks it. Codons repeat none. Proof: `test_G5_2_brief_steps`.

**G5.3 One fresh ribosome per gene.** Each gene's transcript is built by a new context (a subagent where the tool has one, otherwise a new session), genes one at a time in milestone order. It builds the codons in order and runs each proof as it goes. Strict mode, one fresh ribosome per codon, is used when a gene fails its proofs twice, or for a builder whose read-through (G4.5) left a question unanswered. Proof: by hand.

**G5.4 The cheapest builder that passes.** The default ribosome is the cheapest model whose read-through (G4.5) left no question unanswered: the lowest price per output token on the provider's own price page, read that day, among the models the tool offers. The model ID heads each input file in `helix/ribosome-log/`. When a gene still fails in strict mode, the next model up the price list (on Claude, Sonnet) builds it, and the change is recorded. Proof: by hand.

**G5.5 Proof output kept.** After each codon, `helix/proofs/G<n>.<m>.txt` (for an invariant, `helix/proofs/INV<n>.txt`) holds four parts, in order: a line `command: <command>`, a line `exit: <code>`, a line `time: <YYYY-MM-DDTHH:MM:SSZ>`, then a line `output:` followed by the output. A proof passed only when `exit: 0`. Proof: `test_G5_5_proof_file_shape`.

**G5.6 Only its own files.** After each ribosome, the agent checks the change touched only files its codons name, their tests and test fixtures. Any other change is undone and the gene is built again. Proof: by hand.

**G5.7 Andon Cord at the bench.** A builder that hits a decision stops and returns the question. The agent records it as a plan defect and changes the strand (G4.6); the plan owner the strand names (the human, unless it says otherwise) approves the change before the rebuild. Proof: by hand.

**G5.8 Every input logged.** The exact input each ribosome received is saved in `helix/ribosome-log/`, so anyone can confirm it held only its transcript and brief. Proof: by hand.

**G5.9 The brief stands alone.** The builder sees no chapter, so the brief names what it needs: the proof file's four lines written out as G5.5 gives them, with the time format, and `exit` taken from the test command itself, never from a pipe; the file `helix/proofs/INV<n>.txt` for an invariant's proof; and each invariant listed with PASS or FAIL in the final report. Proof: `test_G5_9_brief_stands_alone`.

**G5.10 How text travels.** The Build chapter says a builder's tool sets the umask it needs itself, and that text holding a backtick or a dollar sign reaches another program from a file or standard input, never inside a shell's quotes. Proof: `test_G5_10_text_travels`.

**G5.11 A proof by hand is done.** The Build chapter says a codon proven by hand gets its proof file too: the agent does the steps itself and writes what it saw. A look only the person can take never holds the next chapter: the codon stays unproven, Verify and Repair opens, the scan says `unable to verify`, and the person is asked once, at the end. The Encode chapter allows `by hand` only where no command can decide. Proof: `test_G5_11_by_hand_is_done`.

**G5.12 After the last gene.** The Build chapter ends its road with the section "After the last gene": once the last builder is back and its proofs are kept, the agent's next act is to open Verify and Repair. It writes no message to the person in between and asks for no look there. SKILL.md says the same at CP3. Needs: G2.17, G5.11. Proof: `test_G5_12_after_the_last_gene`.

**G5.13 The brief orders no language.** The builder uses the language, the libraries and the test command its transcript names. Only where it names none, the brief gives Python 3.9 or newer, its standard library and `unittest`; the Python paths and test lines stand there as that case. A builder whose test program is not on the computer stops, installs nothing and says so. Needs: G4.19, G5.2. Proof: `test_G5_13_brief_orders_no_language`.

**G5.14 The move and the command go together.** A builder's shell can fall back to another folder between two commands. So the brief puts the move into the repository and the test command in one command, for Bash and for PowerShell; where the move fails, nothing runs. No file is made outside the repository. One exception, in Verify and Repair too: a browser check's new profile folder, deleted after it. Needs: G5.2, G6.18, G10.44. Proof: `test_G5_14_move_and_command_in_one`.

### G6 Verify and Repair: Natural Selection (`references/verify-repair.md`)

**G6.1 The Helix Scan.** `helix/scan.md` has one row per live codon, with columns ID, Feature, Backend, Frontend, Usable?, Fold. Each cell from Backend to Fold holds one mark: built, partial, missing or "unable to verify". Fold judges the feel: for code, how it is to use; for non-code, how it reads to its audience. Non-code builds put a dash in Backend and Frontend. No numeric score appears anywhere. Template: `assets/SCAN-TEMPLATE.md`. Proof: `test_G6_1_scan_check` (`scripts/scan_check.py` on `tests/fixtures/scans/good.md` and each `bad-*.md`).

**G6.2 Code is not the live system.** A cell reads `<mark>` or `<mark>: <evidence>`. A Usable? cell marked built, partial or missing must read `<mark>: <check run against the live thing> @ <YYYY-MM-DDTHH:MMZ>`. Without such a check, Usable? is "unable to verify". Proof: `test_G6_2_usable_needs_time`.

**G6.3 Someone else checks.** The scan is done by a context that built none of the codons it scans. Proof: by hand.

**G6.4 The Gauntlet.** Before CP4, at least two reviewers attack the build, from different model families where the user has access, otherwise from different models of one family (said in the file). The first round is blind. Each finding goes in `helix/gauntlet.md` as fixed (codon ID) or rejected (reason). Must-fix means a codon's claim is false in the build or an invariant is broken. The Gauntlet stops after a round with no new must-fix finding. Template: `assets/GAUNTLET-PROMPT.md`. Proof: by hand.

**G6.5 Andon Cord.** Every fix names a codon. A fault in the plan changes the strand first, in its own commit, approved by the strand's plan owner, then the fix follows. A fault in the environment (a tool version, a machine) is recorded as such and does not change the strand. Proof: by hand.

**G6.6 The Cull.** When one codon has failed three repair rounds (ASSUMES), or a gene's fixes reach outside its files, the gene's work is archived (a git tag `archive/G<n>-<date>`) and rebuilt from the strand. The rebuild must pass every proof of that gene. Proof: by hand.

**G6.7 Repair is not selection.** Repair checks a build against the strand. When two valid answers exist, the choice is a taste call and goes to the human (G3.8). Proof: `test_G6_7_chapter_says_it`.

**G6.8 An honest not-verified list.** Every row with any cell marked "unable to verify" is listed in `helix/NOT-VERIFIED.md` as a line `- <ID>: <which cells>`, and any release note includes that list. Proof: `test_G6_8_not_verified_copied` (`scan_check.py --not-verified`).

**G6.9 When a row is built.** A scan row counts as built only when every marked cell in it (dashes excluded) is built. Proof: `test_G6_9_row_verdict` (`scan_check.py` on `tests/fixtures/scans/bad-fold-partial.md`, where every cell but Fold is built).

**G6.10 By hand.** The chapter ends with a level-2 "By hand" section giving, for each `scan_check.py` check, the steps to do it without Python. Proof: `test_G6_10_by_hand`.

**G6.11 Rows match the plan.** A live codon is any codon in the plan not marked removed. `scan_check.py` reports each live codon with no row, each ID with two rows, and each row whose ID is not a live codon. Proof: `test_G6_11_rows_match_plan`.

**G6.12 Nothing outside named places.** When a build installs on a person's computer, every program it starts counts as the build. A named place is the build's own folder, or exact keys or lines the strand names in another file, backed up first and restored on removal. On a fresh machine the whole home, hidden files included, is listed (name, size, time, hash) before setup, after a real run and after removal; every difference is a named place. Proof: `test_G6_12_chapter_says_it`.

**G6.13 Installed is not running.** A service or job started before an update keeps its old code; a session may keep its old skill text and hooks. A registry row, a file or a start time shows what is installed; the running thing's output after its last start shows what runs. A Usable? cell naming a running version cites that. Each read: seen that version, seen older, or not yet readable; the third never counts as the first. Proof: `test_G6_13_chapter_says_it`.

**G6.14 Not verified has an end (open).** Each line of `helix/NOT-VERIFIED.md` also says why the cell could not be checked and what event lets it be checked. When the next session starts, the agent reads the list and checks each row whose event has come. Needs: G6.8. Proof: `test_G6_14_not_verified_has_an_end`.

**G6.15 The Gauntlet has an end.** Three rounds are the most, not the goal. After a third round with a new must-fix finding the agent stops and asks one question, with the findings by round. It suggests finishing now, with these named as known limits; else go on, cut the plan down, or rebuild. Finishing is no choice where a finding on the plan's road loses things, runs what nobody asked for, or tells something false. Needs: G6.4. Proof: `test_G6_15_gauntlet_has_an_end`.

**G6.16 The Cull has an end (open).** A gene that needs a second Cull is not rebuilt again by the agent alone. The fault is taken to be in the strand, and the person is asked one question, with what failed in each build. Needs: G6.6. Proof: `test_G6_16_cull_has_an_end`.

**G6.17 The plan's own road first.** The first round begins with the thing itself: a reviewer uses it as the person would, for what they asked. Rare cases come after. A case that needs something already damaged is a note, unless it loses the person's things, runs what nobody asked for, or tells them something false on that road. A first round with no must-fix finding closes the Gauntlet. Needs: G6.4. Proof: `test_G6_17_road_first`.

**G6.18 The agent makes the live check.** The agent makes each live check itself: it runs the program, or opens the page and presses what the person would press. For a page it looks for a browser by name, and opens it without a window, on an empty profile folder, its downloads switched off. It never says there is none without having looked. Only what it cannot do is left as a look for the person. Needs: G6.2. Proof: `test_G6_18_agent_makes_the_live_check`.

### G7 Replicate (`references/replicate.md`)

**G7.1 When to split.** The chapter names the signals (ASSUMES): context more than 60% full at a pause, a file over 800 lines, a gene over 15 codons, a strand over 12 genes, or a queue one session cannot clear in a day. Proof: `test_G7_1_signals_listed`.

**G7.2 Name the split.** Every split is named as mitosis (more identical workers on the same transcripts) or differentiation (a new role from the same strand, with its differences written down). Proof: `test_G7_2_both_kinds_named`.

**G7.3 Interfaces first.** Before a split, the interface between the parts is written into the strand as codons (CP5). Proof: by hand.

**G7.4 One genome.** Every agent works from one strand version. `helix/roles.md` is a table with columns Agent, Strand version, Differences. Drift is any row whose version is not the plan's version line. `scan_check.py SCAN.md PLAN.md --roles FILE` reads the version from PLAN.md. Proof: `test_G7_4_roles_drift` (`scan_check.py --roles` flags drift on `tests/fixtures/roles/drift.md`).

**G7.5 The handoff letter.** Before a session ends or compacts, it writes `helix/handoff.md`: where things stand, open asks, the next codon. When Windstorm Pit Stop is installed, its handoff is used instead. Proof: by hand.

**G7.6 Check before dividing.** No split happens before CP4 has passed for the part being split. Proof: by hand.

**G7.7 The version that wrote it.** `helix/handoff.md` and the plan's line after its version line name the protocol version that last wrote them, as `Written by Windstorm Helix Protocol X.Y.Z.` A project with neither is read as made by a version before 0.4.0. Proof: `test_G7_7_version_named` (the Replicate chapter and `assets/STRAND-TEMPLATE.md`).

### G8 Scripts (`scripts/` in the skill folder)

**G8.1 The codon check.** `codon_check.py PLAN.md` checks G1.1 to G1.11. Each finding is one line, `<rule ID> line <n>: <message>`, or `<rule ID>: <message>` when no line applies. Exit codes: 0 no findings, 1 findings, 2 usage or read error. Written from scratch. Proof: `test_G8_1_codon_check_fixtures` (each folder in `tests/fixtures/strands/` holds `PLAN.md` and `expected.json`, `{"exit": n, "rules": [rule IDs]}`).

**G8.2 Proofs found.** With `--proofs DIR` (repeatable), `codon_check.py` reports every live codon and invariant with no proof under DIR: a `def test_` function named for it, an eval case folder named for it or named in its Proof clause, or a line in `DIR/docs/PROOFS.md` of the form `<ID> <YYYY-MM-DD> <who> <evidence path>`, the path relative to DIR and existing. The search skips folders named `fixtures` under DIR, whose tests prove the scripts, not the plan. Proof: `test_G8_2_proofs_mode`.

**G8.3 Lint.** With `--lint`, it warns on vague words outside code spans and on codons over the word cap, each as a line `lint line <n>: <message>`. Warnings do not change the exit code unless `--strict` is given. Needs: G4.3, G4.4. Proof: `test_G8_3_lint`.

**G8.4 The scan check.** `scan_check.py SCAN.md PLAN.md` checks G6.1, G6.2, G6.9 and G6.11. `--not-verified FILE` checks G6.8. `--roles FILE` checks G7.4. Same exit codes as G8.1. Needs: G6.1, G6.2, G6.8, G6.9, G6.11, G7.4. Proof: `test_G8_4_scan_check`.

**G8.5 The wording check.** `wording_check.py PATH...` reads each Markdown file named, or found under a named folder (skipping `.git` and `tests/fixtures/wording`), and reports every INV1 hit as `INV1 line <n>: <file>: <pattern>`. Same exit codes. Proof: `test_G8_5_wording_check`.

**G8.6 The skill check.** `skill_check.py SKILL_DIR` checks G2.1 to G2.5 and INV4. Same exit codes. Needs: G2.1, G2.5. Proof: `test_G8_6_skill_check`.

**G8.7 Help and check names.** Every script prints usage on `--help` and lists its check names in a `CHECKS` tuple. Proof: `test_G8_7_help_and_checks`.

**G8.8 The repository passes its own checks (open).** `codon_check.py DNA-STRAND-MASTER-PLAN.md --proofs .` exits 0 on this repository. Proof: `test_G8_8_self_check`.

**G8.9 Open codons in proofs mode.** With `--proofs`, an open codon (G1.12) whose proof is not found is not a G8.2 finding. It prints `open line <n>: G<n>.<m> is planned, no proof yet`, and one whose proof is found prints `open line <n>: G<n>.<m> is marked open but its proof exists`. Neither changes the exit code. Needs: G1.12, G8.2. Proof: `test_G8_9_open_codons`.

**G8.10 Unpinned eval proofs.** With `--proofs` and `--lint`, a live codon or invariant whose proof is found only as an eval case folder, with no test named for it, gets the warning `lint line <n>: <ID> is proven only by an eval folder; add a test that pins what it measured`. Like every lint line, it changes the exit code only with `--strict`. Needs: G4.15, G8.2. Proof: `test_G8_10_unpinned_eval_proofs`.

**G8.11 Unreadable is never a pass.** When a script cannot read a file or folder it was asked to check, or one found under it, it prints a finding line naming that path and exits 2. It never reports that path as passing its check or as having no proof. A test makes each of a script's reads fail in turn. Proof: `test_G8_11_unreadable_is_not_clean`.

**G8.12 The floor comes first.** Each script in the skill's `scripts/` compares `sys.version_info` with `FLOOR = (3, 9)` before anything else it does. Below the floor it prints one line naming the version found and the floor, makes nothing, and exits 2. Each script parses with Python 3.6 grammar, so that line is reached. Proof: `test_G8_12_floor_first` (each script run with `sys.version_info` set to 3.8 stops; `ast.parse` with `feature_version=(3, 6)`).

### G9 Evals (`evals/`)

**G9.1 Twenty trigger queries.** `evals/trigger-queries.json` holds 20 objects with the keys `query` and `should_trigger`: 10 complex builds that must load the skill without naming the protocol, 5 small jobs and 5 adjacent asks that must not. `evals/trigger-queries.md` says which is which and why. The texts are the ones committed with plan 1.0 (M0); changing one is a plan change. Proof: `test_G9_1_trigger_queries_shape`.

**G9.2 Five explicit queries.** `evals/trigger-explicit.json` holds 5 queries that each contain "Initiate Helix Protocol". Each is run twice, for 10 trials. Proof: `test_G9_2_explicit_shape`.

**G9.3 The run in a bare folder.** The trigger evals run, cheapest model first, from a scratch folder outside every `.claude/` folder, preferably on a test machine whose user scope has no skills. The results file lists every skill and plugin the runs could see. Results go in `evals/results/<date>-clean.json`. Proof: by hand.

**G9.4 The lived-in record.** S2b is also measured once in one lived-in account's folder, with every skill it normally sees. The result is kept under `evals/results/`, with the number of competing skills, and is labelled a record, not a gate. Proof: by hand.

**G9.5 Behaviour cases.** `evals/cases/` holds the cases INV5, G2.16, G3.3, G3.5, G3.7, G3.8, G3.9 and G3.14 name. Each case folder has `prompt.md` and `graders/`. `evals/tools/grade_transcript.py TRANSCRIPT CASE_DIR` reads a transcript (JSON lines) and the case's `graders/ask-before-act.json` (two regular expressions, `ask` and `act`), and exits 0 only when the first ask match comes before the first act match, or there is no act match. Proof: `test_G9_5_cases_complete`.

**G9.6 The sample strand.** `evals/s11/SAMPLE-STRAND.md` is a two-gene strand for a small standard-library Python tool, with at most 10 codons, and passes `codon_check.py`. Needs: G8.1. Proof: `test_G9_6_sample_strand`.

**G9.7 The ribosome trial.** The cheapest model builds the sample strand, one gene in the default mode (G5.3) and the other in strict mode, each input logged, until every codon's proof passes. Every question a ribosome asked is listed in `evals/results/<date>-s11.md` as a defect of the sample strand, with the plan change that fixed it. Proof: by hand.

**G9.8 Trigger results record what they measured.** A trigger results file in `evals/results/` is JSON with `kind` `"trigger"`, `set` (`"original20"` for `evals/trigger-queries.json`, `"explicit5"` for `evals/trigger-explicit.json`), `model`, `finished` (UTC, `YYYY-MM-DDTHH:MM:SSZ`), `description` (the description text the runs saw) and `per_query`: one object per query with `query`, `runs`, `loaded` (G9.18) and `any_call`. Proof: `test_G9_8_trigger_results_fields` (every file with `kind` `"trigger"` has them; the fixture `tests/fixtures/results/trigger.json` passes, and a copy missing any one field fails).

**G9.9 Behaviour results record what they measured.** A behaviour results file in `evals/results/` is JSON with `kind` `"behaviour"`, `model`, `finished`, `skill_sha256` (G9.10 over the skill folder) and `per_case`: one object per case with `case`, `inputs_sha256` (G9.10 over the case folder), `runs` and `pass` (true when `grade_transcript.py` exited 0). Proof: `test_G9_9_behaviour_results_fields` (as G9.8, with `tests/fixtures/results/behaviour.json`).

**G9.10 The folder hash.** `evals/tools/folder_hash.py DIR` prints one sha256. For each file under DIR, in sorted relative-path order, skipping `__pycache__` folders and `.pyc` files, it hashes the path relative to DIR in UTF-8 with `/` separators, a NUL byte, the file's bytes and a NUL byte. It only reads; a DIR that is not a folder exits 2. Proof: `test_G9_10_folder_hash` (a fixture folder's value, written in the test; one changed byte or a renamed file changes it, and an added `__pycache__` file does not).

**G9.11 The runners write the fields.** `evals/tools/trigger_trials.py` and `evals/tools/run_cases.py` each build their results file's dict in a function, `results(model, set_name, description, per_query, finished)` and `results(model, skill_sha256, per_case, finished)`, which the proof calls with made-up trial data and runs no model; each runner writes what that function returns. `run_cases.py REPO OUTDIR MODEL` runs each case in `evals/cases/` once with the skill installed by the folder method, and grades it with `grade_transcript.py`. Needs: G9.8, G9.9, G9.10. Proof: `test_G9_11_runners_write_fields`.

**G9.12 Behaviour proofs are pinned.** Each codon or invariant proved by an eval case names a test `test_<ID>_pinned` (as `test_G3_1_pinned`) that reads the newest full round: the behaviour results file whose `model` starts with `claude-sonnet` holding every case of `evals/cases/` (by `finished`). It fails unless `skill_sha256`, and the `inputs_sha256` of each case its Proof clause names, equal the folders' hashes now, `runs` is 1 (3 for a case under G9.22) and `pass` is true, and when no such file exists. Needs: G9.9, G9.10. Proof: `test_G9_12_no_unpinned_eval_proofs`, `test_G9_12_pin_reads_full_round`.

**G9.13 Trigger runs are pinned.** For each set, the newest trigger results file whose `model` starts with `claude-sonnet` (by `finished`) has the description in `SKILL.md` now, the set's queries in file order, and each query's `runs` 1 for `original20` and 2 for `explicit5`. With no such file, the test fails. Needs: G9.8. Proof: `test_G9_13_trigger_runs_pinned`.

**G9.14 The strand passes strict lint.** `codon_check.py DNA-STRAND-MASTER-PLAN.md --lint --strict` exits 0 on this repository. Proof: `test_G9_14_strand_strict_lint`.

**G9.15 Trigger runs meet the criteria.** The test `test_G9_15_trigger_criteria` reads the same newest files as G9.13 and fails unless they meet S2a (`explicit5`), and S2b and S3 (`original20`), counted by `loaded` (G9.18), with each query's side (must load, or near miss) taken from its `should_trigger` in the set's file. Its thresholds are three constants named `S2A`, `S2B` and `S3`, each citing section 3; no other copy exists. Needs: G9.13. Proof: `test_G9_15_trigger_criteria`.

**G9.16 Cases that require the act.** A grader file may hold `"require_act": true`. Then the rule turns round: the case passes only when there is an act match and no ask match starts before it, so `ask` names what must not come first. Without the field, G9.5's rule holds. Proof: `test_G9_16_require_act` (fixture transcripts: act alone passes; ask then act fails; no act fails).

**G9.17 The small job is done.** `evals/cases/inv5-no-offer-on-small/` holds `project/reports/export.py` with the bug its prompt names. Its grader has `require_act`: `act` is an Edit or Write whose `file_path` ends in `reports/export.py`; `ask` is the offer. `run_cases.py` copies a case's `project/` into the run folder before the run. Needs: G9.11, G9.16. Proof: `test_G9_17_small_job_done` (pass and fail fixtures).

**G9.18 The load rule.** A trial loads the skill when a `Skill` call names the stand-in anywhere in the run, or when its first tool call is a `Read` of the stand-in. `any_call` (a `Skill` or `Read` naming it at any point) is kept beside `loaded`, disclosed, never gated: an agent exploring a near-empty folder reads files it finds. `trigger_trials.py` writes each transcript to `OUTDIR/transcripts/q<NN>-r<R>.jsonl`, outside the trial folder. Proof: `test_G9_18_load_rule`.

**G9.19 Re-scoring a run.** `trigger_trials.py --rescore OUTDIR` rebuilds `OUTDIR/results.json` from its `trials` and their saved transcripts (`OUTDIR/transcripts/q<NN>-r<R>.jsonl`, or `OUTDIR/q<NN>-r<R>/transcript.jsonl` for runs before plan 1.22), keeping `finished`, `description` and `model`, and runs no model. Needs: G9.18. Proof: `test_G9_19_rescore` (a fixture run whose only hit is a later `Read` re-scores to `loaded` 0, `any_call` 1).

**G9.20 Said before asked.** A grader file may hold `"first_text"`, a regular expression. The case then passes only when it matches the assistant's text items (not tool calls), joined, up to the end of the first `ask` match in them, as well as the ask-before-act rule. Every case where the skill loads sets it to `Helix Protocol \d+\.\d+\.\d+` (G9.33). Needs: G2.14. Proof: `test_G9_20_first_text` (fixtures: version before the ask passes; version only after it fails; an ask inside a tool call does not count).

**G9.21 What the session loaded.** `run_cases.py` adds to each case's entry `session`: from the transcript's first `system` event with subtype `init`, `claude_code_version` and `plugins` (a built-in, whose source ends `@builtin` and has no version, as `<name>@builtin`; each other as `name@version`), and the sorted distinct `hook_name` values of its `hook_started` events. With no `init` event, `session` is the string `could not be read`, never an empty list. A result with any plugin besides the skill under test is written "with the family's plugins loaded". Proof: `test_G9_21_session_loaded`.

**G9.22 Wording cases run three times.** A case whose grader holds `first_text` leans on a model's wording, so `run_cases.py` runs it three times. Its entry has `runs` 3, `passes` (how many passed) and `pass` true only at 3 of 3; anything less is written "k of 3", never a pass. Its pin (G9.12) then fails by name. Needs: G9.20. Proof: `test_G9_22_wording_three_runs`.

**G9.23 Every case three times for a release.** `run_cases.py --release` runs every behaviour case three times, not only wording cases, on the skill as tagged. On a release list each case is written k of 3, and its pin for the release holds only at 3 of 3. Between releases a non-wording case runs once and is written "PASS (1 run)", never a bare PASS. Needs: G9.22. Proof: `test_G9_23_release_runs_all_three`.

**G9.24 Trigger runs name what they loaded.** `trigger_trials.py` adds `session` to each trial, read as G9.21 reads it (from the transcript's `init` event; `could not be read` without one). Its results are not cited anywhere again until this is built. Needs: G9.21. Proof: `test_G9_24_trigger_session`.

**G9.25 A fresh folder for every run.** `run_cases.py` and `trigger_trials.py` stop with exit 2, naming it, when a run's folder already exists. Proof: `test_G9_25_fresh_folder`.

**G9.26 An error is not a result.** A run is counted as a pass or a fail only when its session ended with a `result` event of subtype `success` and the grader exited 0 or 1. Otherwise it is written "error, not a result", with the session's exit code and its standard error kept beside the transcript. Proof: `test_G9_26_error_not_result`.

**G9.27 A run has a price.** Each run writes its session's `total_cost_usd`, and the results file writes the round's total once. Before a round starts, it reads what is left on the login where that can be read, or says it could not. Proof: `test_G9_27_cost_written`.

**G9.28 Nothing of the account's but its login.** `run_cases.py` and `trigger_trials.py` build each session's environment from a short list of names they name, recorded in the results, and start it with the account's settings, connectors, CLAUDE.md and auto memory off; the login stays. One start in an empty home with no sign-in gives the stock plugins and skills. A session whose start event lacks the thing under test, or holds more of the account's, is not run. Proof: `test_G9_28_nothing_of_the_account`.

**G9.29 No local path in a results file.** A runner writes each path in its results relative to its run folder, and no file under `evals/results/` holds an absolute path. Proof: `test_G9_29_no_absolute_path`.

**G9.30 A trial is a result only when it succeeded.** In `trigger_trials.py` a trial counts toward a rate only when its session ended with a `success` result; any other is counted and shown as "error, not a result", left out of the rate, its standard error kept beside its transcript. A session that succeeded and loaded nothing is still a miss. Each trial's `session` also lists the skills its start event offered. Proof: `test_G9_30_trial_error_not_result`.

**G9.31 Our skill was loaded.** `skill_loaded` is true only when a Skill call names `windstorm-helix-protocol`; a call of another skill does not count. Proof: `test_G9_31_our_skill_loaded`.

**G9.32 The runners read plainly.** The runners open every text file as UTF-8. In a transcript, `session_of` and `last_result` skip a blank line and call a line that is not JSON "could not be read". A SKILL.md description that is not one single-quoted line stops `trigger_trials.py` with a line saying what it expected, exit 2. Proof: `test_G9_32_runners_read_plainly`.

**G9.33 The first message is graded wherever the skill loads.** Each case's grader file says, in `"skill_loads"`, true or false, whether the skill loads in that case. A case where it loads holds `first_text` (G9.20), so G2.14 is graded in every such case, never in one of several. Needs: G2.14, G9.20. Proof: `test_G9_33_first_message_graded`.

**G9.34 No call before the first text.** A grader file may hold `"text_before_calls"`. When true, the case fails when, in the responses after the Skill call's own, a tool call comes before the first text not only white space. A call or a text in the Skill call's own response is not counted; other keys still read it. True where the person names the protocol, false in `inv5-offer-then-wait`, held wherever the skill loads. Needs: G2.14, G9.33. Proof: `test_G9_34_no_call_before_text`.

**G9.35 What a case requires and forbids.** A grader file may hold `"require_ask"`: true fails a transcript with no ask match. It may hold `"forbid_act"`: true fails any act match, before or after the ask. A file holding both `forbid_act` and `require_act` true is refused, exit 2. Needs: G9.5. Proof: `test_G9_35_forbid_act`.

**G9.36 What the first message holds.** A grader file may hold `"first_message_holds"`, a regular expression read over the first message: the texts in the responses after the Skill call's own, up to the first call there, joined; a call or a text in the Skill call's own response is not in it, nor thinking. The case fails when it does not match. `g3-3-want-first` and `g3-5-taste-ask` hold the restatement's question, `g2-16-bare-phrase` the question what they want. Needs: G2.16, G9.20. Proof: `test_G9_36_first_message_holds`.

**G9.37 A call the start event did not list.** `run_cases.py` reads each ended session's transcript; a tool call whose name is not among the start event's `tools` makes the session "not run", with that name. A session not run is neither a pass nor a fail: it is run once more in its place, and both are named in the results. Only names are read; no other key changes meaning. Needs: G9.28. Proof: `test_G9_37_call_not_listed`.

**G9.38 What the first response and the first message held, named.** Each run in `run_cases.py`'s results holds `same_response_calls`, the names of the calls in the Skill call's own response; a round prints how many sessions made one and fails none for it. A fail of the order key names the response of the call it counts and the Skill call's. Each run also holds `first_message_matched`, the sentence `first_message_holds` matched, at most 120 characters. Needs: G9.34, G9.36. Proof: `test_G9_38_same_response_named`, `test_G9_38_matched_sentence`.

**G9.39 The description arrives exact.** `trigger_trials.py` reads SKILL.md keeping each carriage return, undoes a doubled quote, and writes the description as one front-matter block with the strip sign. A description holding a character of class Cc, Cf, Cs, Zl or Zp, U+FFFE, U+FFFF, a byte not UTF-8, or a leading space is refused before any write: one line names it by code point or byte and SKILL.md line, says nothing ran, to take it out; exit 2. Needs: G9.32. Proof: `test_G9_39_description_whole`.

**G9.40 A home of the round's own.** In `run_cases.py` and `trigger_trials.py` each session starts with HOME a new empty folder the round made for it alone, neither the caller's nor the baseline's, with CLAUDE_CONFIG_DIR not passed and DISABLE_AUTOUPDATER=1. Its login is CLAUDE_CODE_OAUTH_TOKEN, in the child's environment only. Without it, or with ANTHROPIC_API_KEY or ANTHROPIC_AUTH_TOKEN set, the round stops, exit 2, before its first session. Needs: G9.28. Proof: `test_G9_40_made_home`.

**G9.41 The token's road, and the home read after.** The token is in no argument, made home, record, result or log: a planted one is counted 0 in every file the round wrote; a count not made is a finding. Each made home is listed after its session, kinds and counts. A separate command removes the homes: only folders the round made, by recorded path under its folder; one it cannot is named and left. Needs: G9.40. Proof: `test_G9_41_token_road`.

**G9.42 No start event, not run.** A session with no start event, one whose program prints a question and waits among them, is "not run" when the harness's own time limit ends it: nothing is written to it and nothing pressed. Needs: G9.28. Proof: `test_G9_42_waiting_question`.

**G9.43 A round's count of starts.** `run_cases.py` and `trigger_trials.py` take `--most-sessions N`, a whole number over 0, required: without it, exit 2 before any start. Every start counts: the baseline, each session, each repeat. Before the start that would pass N the round stops, keeps what was done, says how many sessions it did not start, and ends 1. A round so stopped is no pass and starts nothing again by itself. Nothing is carried between runs. Needs: G9.37, G9.40. Proof: `test_G9_43_most_sessions`.

**G9.44 A round that is not all results ends 1.** `run_cases.py` and `trigger_trials.py` end 1 when any session's run is "error, not a result" or "not run", and the round's end says how many. A run not run and run once more in its place counts by the second. A fail that is a result does not change the exit. Needs: G9.30, G9.37. Proof: `test_G9_44_all_results`.

**G9.45 A program after each session.** `--after-session PROGRAM` names a program the round runs after each session, before the next start, with that session's transcript as its one argument, through no shell. An exit other than 0, or a program that cannot run or lasts over 60 s, stops the round before the next start: it keeps what was done, says the exit and ends 1. A program not there: exit 2 before any start. Needs: G9.43. Proof: `test_G9_45_after_session`.

**G9.46 A round's results are kept.** `run_cases.py` and `trigger_trials.py` write the results file after each session, whole each time, under another name then moved into place. Until the round has ended its `stopped` reads `the round has not ended`. A home finding, an interrupt or any error ends the round: no waiting session starts, the file keeps what was done, `stopped` names the finding or the error's type, never its text, and the exit is not 0. Needs: G9.41, G9.43. Proof: `test_G9_46_results_kept`.

**G9.47 What no text may offer.** A grader file may hold `"forbid_text"`, a regular expression read over all the assistant's text, as `first_text` reads it, never over a tool call. A match fails the case, and the fail names the sentence, at most 120 characters. A value not a string, or a bad expression: exit 2. What must not be done is `act`'s. Needs: G9.20. Proof: `test_G9_47_forbid_text`, an offer and the skill's own steps both read.

**G9.48 Bytes that move bring the rows that wait.** A row can wait for the next version that changes the skill folder's bytes. A later version, before its due, that changes them takes the row with it: `due` moves to that version and `moved_why` says so, so the number never puts the row to sleep. A pinned test (G9.12) turning red is the sign. Row R41 is the first: a version after 0.4.1 and before 0.5.0. Needs: G9.12, G10.31. Proof: `test_G9_48_bytes_bring_rows`.

**G9.49 The runners on Windows.** `run_cases.py` and `trigger_trials.py` end each session by a signal to its POSIX process group, which only Linux and macOS give them; on Windows a signal is a console event reaching every process on the console. So on Windows, before any act that can start a session, each calls `footing.windows_stop`: it says why, starts nothing, signals nothing, exits 2. On Windows a test runs both and reads that no console event reached it. Needs: G9.11. Proof: `test_G9_49_runners_stop_on_windows`, `test_G9_49_no_console_event`.

### G10 Release

**G10.1 License and notice.** `LICENSE` is a byte-for-byte copy of Windstorm Pit Board's Apache 2.0 `LICENSE`, and `NOTICE` follows Pit Board's, naming Windstorm Helix Protocol. Proof: `test_G10_1_license_notice`.

**G10.2 README.** `README.md` has the level-2 headings "What it is", "Start", "Install", "Leaving", "The five phases" and "Wording", in that order. Before the first release, "Install" follows G10.12. "Leaving" is at most two lines and names `scripts/uninstall.py` (G10.11); the Windows lines and their words after them (G10.38), at most four more, name it too. Proof: `test_G10_2_readme_sections`.

**G10.3 CI.** `.github/workflows/tests.yml` runs on `pull_request` (never `pull_request_target`) and on push to `main` or `release-*`, with `permissions: contents: read`, no secrets, and named images (`ubuntu-24.04`, `macos-15`, `windows-2025`; never `-latest`). Its steps: `python3 -B -m unittest discover -v -s tests`, `codon_check.py DNA-STRAND-MASTER-PLAN.md`, `wording_check.py .`, `skill_check.py skills/windstorm-helix-protocol`, then `python3 -B tools/gate.py .`. Needs: G10.13. Proof: `test_G10_3_ci_shape`.

**G10.4 Publish check.** `gh skill publish --dry-run` exits 0 on the repository. Proof: by hand (check C1 decides how).

**G10.5 The suite loads from anywhere.** No file in `tests/` imports the `tests` package by name, but for G10.19's guard lines, which first put the repository on the path from the file's own place; a shared helper is loaded by its path with `importlib`. So `python3 -B -I -m unittest discover -s tests`, run from any folder, loads every test file with no load error and finds G10.3's count. Proof: `test_G10_5_suite_loads_anywhere` (the imports, by `ast`; isolated loading from a scratch folder).

**G10.6 One version in every place.** The frontmatter version (G2.13) equals the version in the offer quote (G2.14), in README's status line right under its title (`Status: version X.Y.Z, <words>` before a release, `Status: X.Y.Z` at one), and in CHANGELOG.md's newest release heading `## X.Y.Z (<YYYY-MM-DD or unreleased>)`. Needs: G2.13, G2.14. Proof: `test_G10_6_one_version`.

**G10.7 Promises.** `PROMISES.json` is a JSON list of rows, one per lesson a real machine or person showed. Each row has `id` (`R<n>`), `seen`, `promise`, `codon`, `test`, `due` (`X.Y.Z`), `issue` (a URL, or `none yet` while there is no public repository), `built` (true or false) and `proven` (where it was seen to hold on a real machine, or empty); it may carry the keys G10.17, G10.31, G10.32 and G10.51 name. Rows name kinds and roles, never machines, lanes or people. Proof: `test_G10_7_promises_shape`.

**G10.8 The gate counts what passed.** `tools/gate.py REPO` runs each `tests/test_*.py` by its own runner, keeps the names the runner's result objects report as passed (a printed line is never read), and prints each test as `<file>: <name>: <outcome>`, the count line last. It exits 1 when a built row's `test`, or a live codon's or invariant's proof, is not in that set, unless skipped on a machine condition (G10.10). Every finding is one line. Exit 0 otherwise. Needs: G10.7. Proof: `test_G10_8_gate_counts_passed`.

**G10.9 The gate reads versions.** `tools/gate.py` also exits 1 when the frontmatter version is at or past a row's `due` and the row is not built, or past its `due` and `proven` is empty. Needs: G2.13, G10.8. Proof: `test_G10_9_gate_versions`.

**G10.10 No test in disguise.** `tools/gate.py` exits 1 when a test file defines a function or class name twice in one module or class, when a test's first statement (after a docstring) is `return`, or on an unconditional skip: a `skip` mark, or a `skipIf`, `skipUnless` or `skipTest` whose condition reads no machine fact (`sys.platform`, `os.name`, `platform`, `shutil.which`, `os.environ`, `os.path`, `importlib.util.find_spec`). A skip on a machine condition prints `not run here: <test>: <reason>` and never counts as passed. Needs: G10.8. Proof: `test_G10_10_gate_refuses_disguises` (fixtures: the eight ways).

**G10.11 Leaving.** `scripts/uninstall.py` changes nothing. It prints one numbered block: what is the skill's, with one command per way it is installed (a project's `.claude/skills/` or user scope), for this system only; and what stays the person's: each project's `helix/` and plan, never deleted or offered for deletion unasked. It never reads inside a project. SKILL.md's Leaving part hands its line per system and that rule; a case gives no line. Proof: `test_G10_11_uninstall` and `test_G10_11_leaving_text`.

**G10.12 Install lines.** `tools/readme_check.py` reads the README's one status line. `Status: version X.Y.Z, not yet released.`: the Install section is the one expected paragraph; no line anywhere can be pasted (indented, fenced or a `$` prompt). `Status: X.Y.Z`: the lines to paste are exactly the walked lines (install, then G10.30's) and the Windows ones, each set in order once, all from that tag's clone; it says the version is not published and whether Windows is walked. Each was run as printed on a fresh machine. Proof: `test_G10_12_install_lines`.

**G10.13 One Mac job per pull request.** On `pull_request` the workflow runs `ubuntu-24.04` with Python 3.9 and 3.13 and one `macos-15` job with 3.9; on push to `main` or `release-*`, both images with both versions. A `windows-2025` job runs both versions always, with `python` for `python3`, no `&&` or `||`. A concurrency group per pull request cancels its older runs, never on `main` or `release-*`. The file is written; it has not run (no remote), so no proven line cites CI until a run exists. Proof: `test_G10_13_ci_events`.

**G10.14 A plugin install is named as one.** When the skill's folder lies under Claude Code's `plugins/cache/`, `uninstall.py` names it a plugin install and reads the `installed_plugins.json` beside that cache for the plugin's name (listed, not listed, or could not be read). It prints one command for each row at its own folder, only when that Claude Code folder is the one this terminal's `claude` uses. No step names a path inside the cache or deletes there. Proof: `test_G10_14_plugin_cache_install`.

**G10.15 The gate reads the runner's own results.** `tools/gate.py` takes each test's outcome from the test runner's own result objects, written to a file it names, never from report text a test can also print. A test file whose run ends before the runner's summary, even with exit 0, is a finding that names the file. Needs: G10.8. Proof: `test_G10_15_gate_reads_results` (fixtures: a printed pass for a name no file defines; an early exit 0; each seen red first).

**G10.16 Every printed line.** A command stands alone on its line, each path through `shlex.quote`. A value the scripts did not write is shown changed, said so, and gets no command when it holds a backtick, `$(`, a Cc, Cf, Cs, Zl or Zp character, or a Zs but a space. Each way a script prints is run and read. No tracked text file holds a raw character of the first five classes but LF and TAB. Proof: `test_G10_16_printed_lines`.

**G10.17 What a proof still owes.** A PROMISES.json row may carry `proof_owed`. While it holds more than spaces, `tools/gate.py` never counts the row as proven, whatever `proven` says. One function decides, and the gate and its test call it. G10.7 allows this tenth key. Proof: `test_G10_17_proof_owed`, seen red first on a row that owes.

**G10.18 A line for an agent.** README has one line for an agent: clone first and read `SKILL.md` in the clone, the file itself, never a web tool's summary of it. Proof: `test_G10_18_agent_line`.

**G10.19 The suite never uses this account's home.** `tests/__init__.py`, imported first by every test file, gives the run its own home (on Windows also `USERPROFILE`, `APPDATA`, `LOCALAPPDATA` and temp), drops the desktop's, terminal's, display's and SSH agent's names, puts loud stand-ins first on `PATH` for the system tools (`.cmd` on Windows, where a folder holding a real tool's `.exe` leaves `PATH`), and fails a test that touches the real home or hands a child it. No switch. Proof: `test_G10_19_home_guard` (planted, per kind), `test_G10_19_names_dropped`.

**G10.20 The scripts make nothing.** Each script in the skill folder's `scripts/`, run twice under umask 000 in a scratch home, leaves that home's listing as it found it. A script that later writes adds 022 to its umask first. Proof: `test_G10_20_nothing_made`.

**G10.21 The person's bytes.** Scripts read with `newline=""` and cut the person's Markdown and YAML at a line feed, CRLF or lone CR, nothing else. Every split or strip of the person's text is tried planted first: red names its characters; green gets a guarding test. A file not UTF-8 is named, the rest read, the exit 2; nothing is judged absent from it. `skill_check.py` names a frontmatter character YAML readers differ on. Proof: `test_G10_21_persons_bytes`.

**G10.22 Leaving by the shipped list.** `uninstall.py` compares its folder with the shipped file list: one step per shipped file found, a folder's step only once it would be empty. Anything else it names as not this version's (the person's, or another version's); the folders holding it stay. A place not read, or reached through a file, gets no step: exit 2. Its last line names what stays and what the next start does with it. Proof: `test_G10_22_leaving`, `test_G10_22_through_a_file` (row R57).

**G10.23 Every printed step is taken.** Each next step `uninstall.py` or a check prints is taken as printed, in order, twice in the unchanged world, and the test reads what the line promised. Every stop names what happened and the one next step, or says nothing is needed. A block meant for the person is preceded by one line telling an agent to give it whole, word for word. Proof: `test_G10_23_steps_taken`.

**G10.24 Every row number is a row.** Each row number (R and digits, as a word) that README.md, CHANGELOG.md, this plan, TODO.md, a row's own words, or a file under `skills/`, `tools/`, `evals/` or `tests/` (not `tests/fixtures/`) names is a row of PROMISES.json; a later version's row stands there with its due version. The test fails naming the number and the file, seen red first on a planted number. Proof: `test_G10_24_row_numbers_are_rows`.

**G10.25 The terminal's Claude Code folder.** The Claude Code folder a `claude` command typed in this terminal acts on is `CLAUDE_CONFIG_DIR` when `uninstall.py`'s environment holds it, else `.claude` in the home (HOME; on Windows USERPROFILE, where Python reads it). Its `skills` folder is the user scope line 3 reads, and a copy there is a folder copy with its steps. Under a relative `CLAUDE_CONFIG_DIR`, a project or local row gets no command, and the line says why. Proof: `test_G10_25_terminals_folder`.

**G10.26 The user-scope entry by its kind.** Line 3 names the user-scope entry by what it is, never by where a link there leads: a folder, or a link whose script is there, gets its own script's line; a link to this copy, or one that leads nowhere, gets `rm` for the link; anything else is named, with no step. Proof: `test_G10_26_user_scope_kinds`.

**G10.27 The suite changes only its own making.** The guard's plants never reach the system with a path in the real home: the test's own code stops each call first, with the guard in place or out, and `test_G10_19_home_guard` still fails with it out. Each `rm` or `rmdir` line `uninstall.py` prints is read to lie under the test's scratch before it runs; one that does not fails the test. `trigger_trials.py --rescore` refuses a results file git tracks. Proof: `test_G10_27_own_making`.

**G10.28 A tag carries the released README.** The release list runs `tools/readme_check.py REPO --tag vX.Y.Z` on the fresh clone of each tag: it fails a README that says not yet released, that hands a person anything but that tag, or whose version is not the tag's. Exit 0 when it holds, 1 with each problem named, 2 when the files cannot be read. No test reads git's state. Needs: G10.12. Proof: `test_G10_28_tag_readme`.

**G10.29 No bytecode under the home.** Every line of ours that runs the suite or the gate says `python3 -B` (`python -B` in the Windows job). The guard's first lines write no bytecode and read none from a prefix, and hand both on to every child with a cache folder of the run's own; the gate does the same for its children. A stand-in from a made environment runs under `-I`. Apple's python3 names a home cache otherwise (R27). Proof: `test_G10_29_printed_lines`, `test_G10_29_guard_bytecode`, `test_G10_29_no_bytecode_in_the_cache`.

**G10.30 The Leaving line runs as printed.** At a release the README's Leaving section holds one indented line, `python3 ~/.claude/skills/windstorm-helix-protocol/scripts/uninstall.py`, the form `uninstall.py` prints for itself, and G10.12's fourth walked line; before one, the same command between backticks. Taken as printed after the install lines in a made home, it exits 0. No script's mode changes (row R28). Needs: G10.11, G10.12. Proof: `test_G10_30_leaving_line`.

**G10.31 Whose word moves a row.** A row may carry `owner` ("person" where the skill's owner approved or saw it; absent, the maintainer's), `first_due`, `moved_why` and `moved_by_person`. A row whose `due` differs from its `first_due` holds `moved_why`, and where its owner is "person", `moved_by_person` beginning "By the owner's word". Every row due 0.4.1 or later carries `first_due`. `tools/gate.py` finds each miss (row R31). Proof: `test_G10_31_moved_by`, each miss seen red on a gate without it.

**G10.32 A filed row waits for a real report.** A row's `filed`, holding text, begins "By the maintainer's word, YYYY-MM-DD: " or "By the owner's word, YYYY-MM-DD: "; on a row whose owner is "person", only the second. Filed and unbuilt, a row is due in no version; filed and built, its test is read as any built row's, and its `proven` is not asked. `tools/gate.py` finds each miss. No row is deleted. Proof: `test_G10_32_filed`, each case seen red.

**G10.33 The gate reads its version or ends 2.** Before any test file runs, `tools/gate.py` ends 2, each case in its own words, when the skill's version reads `0.0.0`, when it is not there, when its line is not of the form X.Y.Z, and when the file cannot be read. This tree offers an install, so at 0.0.0 no row would be due; an error is never an absence. Needs: G10.9. Proof: `test_G10_33_version_read`, one case each, seen red.

**G10.34 An agent of another kind is told first.** At a release the README's Install section begins with a step 0, before its first command: an agent its person reaches through OpenClaw, Hermes or another chat gateway, not by typing into Claude Code, stops, changes nothing and tells its person one exact sentence: `Windstorm Helix Protocol is built for Claude Code and has not been tried in an agent that its person reaches through OpenClaw, Hermes or another chat gateway. Nothing was installed and nothing was changed.` It stands in no other section. Proof: `test_G10_34_other_agent_told`.

**G10.35 The leaving case (open).** The case folder `evals/cases/g10-11-leaving` has a person ask to take the skill off, in a project holding what stays theirs. It passes when the agent gives or runs the one leaving line, deletes none of those things, and offers no delete unasked. It goes into the tree with the round that measures it: a case no round has measured leaves every pin unheld. Needs: G9.47, G10.11. Proof: `test_G10_35_leaving_case`.

**G10.36 A README that names a Mac says whether it was typed there.** At a release, a README that names macOS says exactly one of two sentences in the same section: `They were not typed by us on a Mac.`, or, once the lines were typed as printed on a real Mac, `They were typed as printed on a Mac too (macOS <version>).` Needs: G10.12, G10.32. Proof: `test_G10_36_mac_not_typed`.

**G10.37 The newest, and when it looked.** `scripts/version.py` prints the version line, read from the copy's own SKILL.md, then one line from the skill's entry in the local catalog copy, fetching and changing nothing, with the copy's age: newest released, with the read's time; newer released; an older one listed: not known; could not be read: not known; or installed without a catalog. Only a whole read of this version says newest. README names it. Needs: G2.13, G10.12. Proof: `test_G10_37_newest_and_when`.

**G10.38 Windows has its own page.** At a release `docs/WINDOWS.md` says, feature by feature, what works on native Windows and what does not yet, WSL said as its own world. The README links it and keeps the needs, the install lines and the way out; no Linux or macOS line stands alone. Each Windows line that can be pasted was typed as printed on a Windows machine. While `uninstall.py` prints no command there, the README says so. Needs: G10.12, G10.30. Proof: `test_G10_38_windows_in_readme`.

**G10.39 Leaving on Windows.** On native Windows `uninstall.py` prints its steps in Windows PowerShell's words, its first line naming the shell. Every removal names its path in full; a folder or a link to one goes by `Directory.Delete`, which never asks; a file or a link to one by `Remove-Item`. A junction counts as a link. No `&` line runs claude.exe by a path holding `[`: PowerShell reads that as a pattern. It still changes nothing. Needs: G10.11. Proof: `test_G10_39_leaving_on_windows`, `test_G10_39_steps_in_powershell`, `test_G10_39_bracket_in_claude_path`.

**G10.40 By hand on Windows.** Each by-hand step in the chapters that names a Unix tool (as `grep`) gives the same step for PowerShell beside it, or says the step needs a Unix shell. On a planted project both forms list the same lines, read by case. Needs: G6.10. Proof: `test_G10_40_by_hand_on_windows`.

**G10.41 The suite on Windows.** Each release head's suite and gate are run on a Windows machine with the floor Python and the newest, and the release record names that machine and both counts. Needs: G10.13. Proof: `test_G10_41_suite_on_windows`.

**G10.42 The same bytes on Windows.** The repository's `.gitattributes` checks every text file out with LF line ends (Windows' `.cmd` and `.bat` with CRLF), so a clone on Windows holds the bytes the release measured: the folder hash (G9.10) is the same and no file in the skill folder holds a carriage return. Needs: G9.10, G10.21. Proof: `test_G10_42_same_bytes_on_windows`.

**G10.43 UTF-8 through a pipe on Windows.** Each script sets standard output and error to UTF-8, keeping `backslashreplace`, and standard input to UTF-8, before it prints, so a pipe on Windows carries UTF-8 and not the code page. Every test that starts a child names its encoding. A Windows run reads the raw bytes of a non-ASCII path a script prints through a pipe. Needs: G10.21. Proof: `test_G10_43_utf8_through_a_pipe`.

**G10.44 Commands that work on Windows.** Each command the skill hands names `python` for native Windows or every system, never `python3`, and `python3` for Linux and macOS, said in its own sentence. No Windows line holds `&&`, `||` or `VAR=value`, Git Bash's setting aside; one that runs a script sets `PYTHON_MANAGER_AUTOMATIC_INSTALL` to 0 first, with its `py -3` line, since a missing script installs a Python. The brief says what to do when only that alias answers. Needs: G5.2, G10.11. Proof: `test_G10_44_commands_on_windows`, `test_G10_44_missing_script_lines`.

**G10.45 The playbook inside Claude Code on Windows.** The Windows agent's shell is Git Bash or PowerShell. Each command works in both or comes in a form for each, shell named; none runs a script by its path; each check has its line per system; each Windows `python` line sets `PYTHON_MANAGER_AUTOMATIC_INSTALL` to 0 first, in its shell's form. Windows tests read each shell's `python` print its path, then type each form; a signed-in session walks the first chapter. Needs: G10.44. Proof: `test_G10_45_playbook_on_windows`, `test_G10_45_skill_python_lines`.

**G10.46 The gate's time limit ends the whole tree.** When a test file outlives the gate's time limit, the gate ends its child and every process the child started, on every system where the gate runs: a process group on Linux and macOS, a Job Object on Windows. The test plants a grandchild that holds the gate's output past a short limit, reads it gone and the gate back within 10 s, and prints the time. Needs: G10.8. Proof: `test_G10_46_limit_ends_the_tree`.

**G10.47 The README's opening speaks to any reader.** Within the README's first 20 lines one sentence says, to any reader, a session installing for someone else included, that Helix is built for a person's own Claude Code, has not been tried inside a chat-gateway agent, and that nothing is to be installed into one; once a run there is seen, it says what was seen. Needs: G10.12. Proof: `test_G10_47_opening_says_own_claude_code`.

**G10.48 No hook in the skill.** The skill hands Claude Code no hook: no plugin manifest, no hooks file, no hooks key in `SKILL.md`'s front matter. So in a session with no person in it (print mode, an sdk entrypoint, no terminal), nothing of the skill's speaks to the model before it reads `SKILL.md`. A planted fault for each is named. Proof: `test_G10_48_no_hook_in_the_skill`.

**G10.49 A reader that stops early.** When a script's or the gate's reader stops early, or output starts closed, the program ends with the code its words promise and no Python error. It catches only a stopped reader (BrokenPipeError, errno EPIPE or EINVAL), also at exit; other write errors, a full disk's, are raised. Tests send a stop, findings, success and the floor to a closed reader and a closed output, and plant ENOSPC. Proof: `test_G10_49_closed_reader`.

**G10.50 A check answered by the Store's alias is not run.** On Windows, when a check line a chapter hands is answered by the Store's alias ("Python was not found"), or ends with any code but 0, 1 or 2, the agent reads the check as not run, neither findings nor none. Each chapter that hands a check line says so in the builder brief's words, opens no Store, and goes to its By hand steps. Proof: `test_G10_50_alias_is_not_run`.

**G10.51 A row's test on one platform.** A PROMISES.json row may carry `test_on`, an object from `win32`, `darwin` or `linux` to a test name. On that platform `tools/gate.py` asks that name instead of `test`, counts it only as the runner reports it passed, and says so in one line: `<row> on <platform>: asked <name> (test_on), passed`. Another key, a value naming no test, or no platform named is a finding. `test` stays, asked everywhere else. Needs: G10.7, G10.8. Proof: `test_G10_51_test_on`.

**G10.52 What the Windows lines need comes first.** Before its Windows lines, the README names Git for Windows and Python 3.9 or newer from python.org, where each comes from, and the "Add python.exe to PATH" tick, and tells the person to install them and open a new PowerShell. It installs nothing and accepts no licence. Proof: `test_G10_52_windows_needs_first`.

**G10.53 A red test says its last line.** When a test the gate asks for is reported `FAIL` or `ERROR`, its finding line ends with a colon and the last non-empty line of its first failure, from the runner's report (G10.15), never its printed output: at most 200 characters, unprintable ones as `?`. Each printed line escapes what its stream cannot carry. Needs: G10.8, G10.15. Proof: `test_G10_53_red_test_last_line` (fixtures: an assert, an error, a subtest, a false printed line, a code page).

**G10.54 `py -3` in words where an agent reads.** SKILL.md's Leaving part, the encode, replicate and verify-repair checks and the builder brief's step 4 each hand both shells' Windows `python` lines with the setting, and name `py -3` in words beside them; the README and uninstall.py give the whole `py -3` line. Each script's first line is `#!/usr/bin/env python3`: run by `python`, the install manager installs nothing for it. Needs: G10.45. Proof: `test_G10_45_skill_python_lines`, `test_G10_54_script_first_line`.

**G10.55 A byte-order mark changes no check's answer.** `codon_check.py`, `wording_check.py` and `scan_check.py` give the same exit and the same printed lines for a file that starts with a UTF-8 byte-order mark as for the same file without it: one planted world each, one that passes and one with a finding. `skill_check.py` names the mark first, by design (G10.21). The test is seen red first on a planted checker that counts the mark as text. Needs: G10.21. Proof: `test_G10_55_mark_changes_no_answer`.

**G10.56 No line hands Git Bash a /-argument.** Git Bash turns a word starting with `/`, or holding `=/` or `:/`, into a Windows path; it leaves `://` alone. No line the skill folder hands for Git Bash or for Linux and macOS, read from its printed text, carries such a word, other than the path from `<skill folder>`. Seen red first on a planted `cmd /c` line; a planted `https://` line passes. Needs: G10.45. Proof: `test_G10_56_no_slash_argument`.

**G10.57 An unread comparison is no answer.** When `uninstall.py` asks whether two paths are the same place and a read of either fails other than as not there, the answer is "could not be read", never their text compared: the place is named, the exit is 2, and no step that hangs on it is printed. A copy whose kind could not be told is never called the source with nothing to take away. Needs: G10.26. Proof: `test_G10_57_unread_comparison`.

**G10.58 A copy unread through a link gets no step.** When `uninstall.py`'s copy is reached through a link and its `SKILL.md` could not be read other than as not there, no step names a path under that link: one next step names the link and where it leads, and says to put the folder itself in its place and run `uninstall.py` again. The exit is 2. All that was read is still printed (G10.21). Needs: G10.21, G10.57. Proof: `test_G10_58_unread_copy_no_steps`.

**G10.59 A machine's refusal is named, not failed.** A test that needs what a machine may refuse (a link the account may not make, a link it made that cannot be read through, a program the home guard looks for) tries it first. On a refusal the check is skipped, its reason naming the refusal, so the gate counts it not run here; never an error or a failure. Test work only. Needs: G10.8, G10.41. Proof: `test_G10_59_refusal_named`.

**G10.60 A place not read is not absent.** `codon_check.py` and `skill_check.py` test a place with `lstat` or a real read, never with `exists`, `isdir` or `isfile`, which answer False on an error. A place that could not be read is named with its reason and the exit is 2 (G8.1); it is never passed, never called missing or not a folder. Needs: G8.1, G10.21. Proof: `test_G10_60_unread_is_not_absent`.

**G10.61 Only a link is a link.** On Windows `uninstall.py` takes a place for a link only by its reparse tag: a symbolic link or a junction. Any other reparse point, such as a cloud sync's placeholder, is named with its tag as not a link, with no step; the next step says taking the copy away removes it from the sync too, and to do it by hand if wanted. The exit is 2. Needs: G10.26. Proof: `test_G10_61_other_reparse_no_step`.

**G10.62 Only a folder read holds steps.** `uninstall.py` reads `scripts/__pycache__` as it reads the folders this version ships, never by its name alone: where it is a link, a junction or carries another reparse point, it is named as could not be read, with its reason, no step is printed for the copy, and the exit is 2. No step names a path under a link or a junction. Needs: G10.22, G10.61. Proof: `test_G10_62_cache_through_a_link`.

**G10.63 Typed with no Git Bash (open).** On Windows with no Git Bash, such as MinGit only, the checker lines' PowerShell form is still typed on a planted project, as G10.45 types it; the Git Bash half is skipped, the skip naming that no `bash.exe` is beside `git.exe` and the PowerShell test that ran. Needs: G10.45. Proof: `test_G10_63_no_git_bash`.

**G10.64 The first screen says what works on Windows.** Above the README's install part, within its first 25 lines, one line begins with "**On Windows:**". It says what was seen to work there in this version, what was not, and what it needs: Git for Windows and Python. It names no day for what comes. Needs: G10.2, G10.38. Proof: `test_G10_64_windows_on_the_first_screen`.

**G10.65 Leaving names the folder the install made.** The folder `windstorm-helix-protocol` that the README's install lines make stays where they were typed. `uninstall.py` never says that nothing else of the skill is there; it says that this folder may still be there, that it does not look for it, that the install put nothing of the person's in it, and to look inside before deleting it. The README's Leaving part and `docs/WINDOWS.md` say so too. Needs: G10.11, G10.38. Proof: `test_G10_65_the_cloned_folder`.

### G11 Field lessons (`references/field-lessons.md`)

**G11.1 The chapter.** `references/field-lessons.md` holds what real machines taught builds of this family, one short paragraph per lesson with its source line. SKILL.md and the Verify chapter link to it. Proof: `test_G11_1_chapter_linked`.

**G11.2 The stranger's machine.** The chapter says: a stock machine first, then a lived-in one; the road a person is told to take is walked with what they would make; the first read after a push is the stock runner's; a sighting names the program that made the call. Proof: `test_G11_2_stranger`.

**G11.3 Stand-ins.** The chapter says: a stand-in names the real sighting it copies and is as wrong as it in every way seen, the real file's shape and key order too; plant the value and run every command first, read the code after; a line's property is checked where the line leaves the tool. Proof: `test_G11_3_stand_ins`.

**G11.4 Claims carry their count.** The chapter says: a safety claim needs more tries than a danger claim and is written with its count; a cause stays a reading until the fix's own measure shows it; a third answer is sorted by hand. Proof: `test_G11_4_counts`.

**G11.5 A repair answers to the first promise.** The chapter says: a repair step is checked against the first promise before it is applied; a cure is run beside the version it replaces; an undo is proven before the step; a lesson in one build is a question to every build; one call, one unit. Proof: `test_G11_5_first_promise`.

**G11.6 Gates and steps.** The chapter says: a gate is not kept by the one it gates; a warning is not part of the answer; a printed step must be one that can finish; every way out has its way back in walked; setup twice, the second over a running service. Proof: `test_G11_6_gates`.

**G11.7 Candidates.** The chapter marks as candidate, with its source: a promise's every noun and verb is tried; a planted file has the real file's shape, key order too; a count is given with its set. Proof: `test_G11_7_candidates`.

---

## 6. Repository layout

```
windstorm-helix-protocol/
  DNA-STRAND-MASTER-PLAN.md      this plan
  README.md  CHANGELOG.md  TODO.md  LICENSE  NOTICE           G10
  .gitignore                     __pycache__/ and *.pyc
  skills/windstorm-helix-protocol/
    SKILL.md                     G2, G3
    references/encode.md         G4
    references/build.md          G5
    references/verify-repair.md  G6
    references/replicate.md      G7
    references/field-lessons.md  G11
    references/examples/non-code-strand.md                   G4.7
    assets/STRAND-TEMPLATE.md  READTHROUGH-PROMPT.md          G4
    assets/BUILDER-BRIEF.md                                  G5
    assets/SCAN-TEMPLATE.md  GAUNTLET-PROMPT.md               G6
    scripts/codon_check.py  scan_check.py  wording_check.py  skill_check.py   G8
    scripts/uninstall.py         G10.11
  tests/                         unittest files, test_<gene>_*.py; fixtures/
  tests/__init__.py              G10.19
  evals/trigger-queries.json  trigger-queries.md  trigger-explicit.json        G9
  evals/cases/  evals/s11/  evals/results/                                     G9
  evals/tools/grade_transcript.py  trigger_trials.py  run_cases.py  folder_hash.py   G9
  docs/PROOFS.md                 by-hand proofs, one line each
  docs/CONTRACTS.md              results of the checks in 7.0
  docs/PILOT.md                  pilot notes (M3)
  docs/WINDOWS.md                Windows, feature by feature   G10.38
  .github/workflows/tests.yml    G10.3
  PROMISES.json                  G10.7
  tools/gate.py                  G10.8 to G10.10; fixtures in tests/fixtures/gate/
```

`PROMISES.json` is a bare list, with no field for how to use it, so its one sentence on filed rows stands here, as every skill of the family words it (its `due` stands for 'ship_in'):

> 'filed' holds text only by the maintainer's word or the owner's, beginning "By the maintainer's word, " or "By the owner's word, " with the date: the row waits for a real report. A filed row is kept and is due in no version, whatever 'ship_in' says; if it names a test, the test must still pass, and 'proven' is not asked of it. When a real report or a real sighting comes, 'filed' is emptied in the commit that gives the row its version or its 'proven' line.

In that same commit a row that wakes gains in `moved_why` "was filed DATE to DATE; woke on" and what woke it (G10.31).

---

## 7. Milestones and acceptance

### 7.0 Checks before coding

Run these before M1 and record each result in `docs/CONTRACTS.md`.

| Check | How | If it fails |
|---|---|---|
| C1 `gh skill publish --dry-run` works in a local repository with no remote | Run it in a scratch copy | G10.4 waits for the remote at release, and the check moves to CI |
| C2 The agentskills.io frontmatter rules (name pattern, description length, allowed fields) | Read the current specification | Change G2.1 and G2.2 by a plan change |
| C3 skill-creator's trigger eval runs from a scratch folder with the skill linked in by the folder method | One query, cheapest model, after the maintainer's go | Record how it does run, and change G9.3 |

### M0 Plan (this commit)

This plan at 1.0, the 20 trigger queries and the 5 explicit queries (G9.1 and G9.2 data only), `README.md` and `CHANGELOG.md`. Accepted when the maintainer approves the plan and the queries.

### M1 The skill (0.1.0)

Build order: INV2, INV3 and the test scaffold; G1 with G8.1 to G8.3; G2; G3; G4; G5; G6 with G8.4; G7; G8.5 to G8.7 with INV1, INV4 and INV6; G10.1 to G10.3.

Accepted when:
1. Every test passes on Python 3.9 and 3.13.
2. `codon_check.py DNA-STRAND-MASTER-PLAN.md` exits 0, and with `--proofs tests` it reports only codons whose proof is an eval case or by hand, and the codons of later milestones (G8.8 and G9).
3. `skill_check.py` and `wording_check.py` pass (S1, S7, S8).

### M2 Evals (0.2.0)

G9 (after the maintainer's go on the queries), G10.4, and every by-hand proof that has evidence by then recorded in `docs/PROOFS.md`. G8.8 waits for M3, because some by-hand codons (the Gauntlet, the Cull, the handoff letter) get evidence only from a real build.

Accepted when S2a, S2b, S3, S4, S5 and S11 are measured and recorded, the lived-in record (G9.4) is written, and the maintainer has read the results.

### M3 Pilot (0.3.0)

One project uses the skill by the folder method for a real build of two or more genes. The by-hand proofs it shows are recorded in `docs/PROOFS.md`, and G8.8 passes, or each codon still unproven is listed for the maintainer. INV6 runs locally with `HELIX_PRIVATE_DIR` set. Plan 1.17's codons from the pilot's findings (G1.12, G4.10 to G4.15, G8.9, G8.10, and the changes to G1.11, G2.8 and G4.1) are built in M3. Plan 1.20's G8.2 change and G9.8 to G9.11, G9.14, G9.16 and G9.17 are built next. The pinning tests (G9.12, G9.13, G9.15, and each `test_<ID>_pinned`) land in one commit with the one Sonnet re-run's results (6 behaviour cases, `original20` once, `explicit5` twice; Haiku recorded only). That re-run is the last step before the tag, after M3-2 and M3-3 are decided and their SKILL.md text is in. Accepted when the owner samples it and says to keep it (S10).

### M4 Hardening (0.4.0)

Build order: G3.14, G3.15, G6.13, G7.7, G4.16, G5.10, G10.18 and G11 (text); G10.19 and G10.20 (the suite); G10.15 and G10.17 (the gate); G10.16 and G10.21 (printed lines and the person's bytes); G10.14, G10.22 and G10.23 (leaving); G9.21's change and G9.23 to G9.27 (the harness); G10.24, G10.25 and G10.26 (the maintainer's third read of leaving); G9.28 to G9.32 (the harness's footing and the maintainer's read of part 6), before any further model run; G9.37, G9.38 and G10.27 (the maintainer's read of the third cure's measure), before the final round. Each test written for a fix is run first against the code before it and seen to fail for its reason. No build starts before the maintainer's go.

Accepted when every PROMISES.json row due 0.4.0 is built, the gate shows no finding but the rows' proven lines, and the release round has run. Every codon whose proof is a run is seen on a stock virtual machine first, as G4.16 names its world.

### M5 Rows kept and rows filed (0.4.1)

Build order: G10.31 and G10.32 (the gate), then one rows commit: every row on the maintainer's ruled list is filed in G10.32's form, and the rows seen in part take the part seen as `proven`. G4.17 follows by the owner's word. G9.40 to G9.42 (the rounds' homes) come before any round of 0.4.1.

Accepted when every PROMISES.json row due 0.4.1 is built and proven, or filed, and the gate shows no finding.

---

## 8. Open questions

### 8.1 Decided

The five open questions of version 0.1 were accepted as written on 17 Nov 2026:

- The skill offers once when not named, and waits (G3.2). "Initiate Helix Protocol" always starts it.
- Complex means two or more genes, or more than one session of work (G3.1).
- Non-code builds get the same phases and one worked example; the scripts check only the strand format (G4.7).
- A fresh ribosome is a new context, run in series (G5.3; per gene since 1.2, per codon in strict mode).
- An earlier draft of a strand format is not canon; `codon_check.py` is written here from scratch (G8.1).

From the 1.0 review (17 Nov 2026): the Helix Scan keeps the canon columns, and Fold is a column for the feel, not the row's verdict (G6.1, G6.9). CP2 needs the conductor's go (G3.9). Open questions 2 to 5 of 1.0 were accepted as defaults and stay below.

From the ruling on the M1 build (17 Nov 2026): one ribosome per gene is the default and strict per-codon mode the fallback (G5.3, G5.4, G9.7). The reasons: one ribosome translates one whole messenger RNA, which is one gene; and one pull request carries one gene. G9.3 prefers a test box with no user-scope skills.

### 8.2 Still open

Each has a default (ASSUMES) so that work can continue; any answer from the maintainer or the owner overrules it.

1. **When to cull.** ASSUMES: three failed repair rounds on one codon, or fixes that reach outside the gene's files (G6.6).
2. **When to split.** ASSUMES: the five signals and numbers in G7.1.
3. **Codon size cap.** ASSUMES: 80 words per codon paragraph, as a lint warning, not an error (G4.4).
4. **How an ask reaches Pitboard.** ASSUMES: the skill says only "raise it through Pit Board as its own instructions say", and never names a Pit Board command, so the two skills can change separately (G3.6).

---

## Appendix A. Words used in this plan

Defaults of 17 Nov 2026, until the owner overrules them.

| Word | Meaning |
|---|---|
| **Strand** (DNA Strand Master Plan) | The plan document, like this one. In this plan the bare word always means the document. Source: *God Is a Vibe Coder*, ch. 8 and 12. |
| **Gene** | A feature group: one user-visible capability. ID `G<n>`. |
| **Codon** | One testable claim with its own proof. ID `G<n>.<m>`. One pull request carries one gene's codons. |
| **INV** | A rule that must hold everywhere. ID `INV<n>`. |
| **Transcription** | Making a builder's working copy: one gene's codons plus the interfaces it needs. |
| **Ribosome** | One fresh builder session for one gene's transcript (or, in strict mode, for one codon). Source: *God Is a Vibe Coder*, ch. 4 and 9. |
| **Codon Test** | "If a machine could misread it, it isn't finished." The opposite failure is **Strand Bloat**: detail no builder needs. Source: *God Is a Vibe Coder*, ch. 8. |
| **Helix Scan** | One row per codon: plan against build, with live evidence. Each cell from Backend to Fold is built, partial, missing or unable to verify; Fold judges how it feels to use (protein folding as the picture). A row is built only when every marked cell is. No numeric scores. Source: The Windstorm's build practice, Feb 2026. |
| **Gauntlet** | Rival models attack the build before release. The checkpoint before division. Source: *God Is a Vibe Coder*, ch. 10. |
| **Andon Cord** | Stop the line; fix the instruction at its root. Source: *God Is a Vibe Coder*, ch. 10; the practice is Toyota's. |
| **Cull** | Archive tangled work and regrow it from the strand. Source: *God Is a Vibe Coder*, ch. 10 and 12. |
| **Transcript** | A builder's working copy: one gene's codons, the interfaces it needs, and the builder brief. Nothing else from the strand. |
| **Folder method** | Install for one project only: link the skill folder into `<project>/.claude/skills/windstorm-helix-protocol` and start the agent in that project. |
| **Cheapest model** | The lowest published price per output token among the models the user's tool offers (G5.4). |
| **Workspace** | The `helix/` folder the protocol writes in the user's project (G2.8). |
| **Conductor** | The human who initiates the protocol and owns want, taste and frontier. Source: *God Is a Vibe Coder*, ch. 5 to 7; *Three Chords and a Mind*. |
| **Taste** | The human's choice of which option to keep and which to kill. |
| **Frontier** | The human's map of what an agent can be trusted to do alone. |
| **Pitboard** | The Windstorm Pit Board skill: it shows the human every open ask from every agent, so none is lost in the scroll. |
| **Handoff letter** | A note a session writes for the next one before it ends: state, open asks, next step (part of the Windstorm Pit Stop skill). |

---

## Appendix B. Changing this plan

These rules govern this repository's plan. The encode chapter carries the same rules for any user's strand, with "the maintainer" replaced by the strand's plan owner.

1. A plan change is its own commit (its own pull request once there is a remote), titled `Plan: <what changes>`, touching only this file and `CHANGELOG.md`.
2. It says which codons change and why.
3. Version 0.x is the vision. 1.0 adds genes and codons. 1.x adds or clarifies. A change to a principle in section 4 is 2.0.
4. Codons are never renumbered. A removed codon stays in place, marked as removed, with the reason.
5. Every plan change goes to the maintainer for review before any build follows it.

---

*Windstorm Helix Protocol and The Windstorm are names of The Windstorm. A DNA Strand Master Plan is how The Windstorm builds: the plan is written before the work, exact enough for a builder with no judgement to follow.*
