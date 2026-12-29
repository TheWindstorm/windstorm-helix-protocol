# Encode

This chapter turns the want into the strand: a plan made of genes, codons and invariants. Each codon carries its own proof. Each codon is small on purpose, so a cheap builder can carry out each one without judgement.

**Opens when** the person has confirmed the want (CP1). **Ends when** the person says go (CP2). **Then** open [Build](build.md) and follow it: the agent that wrote the plan builds nothing itself.

## Writing the strand

Start from `assets/STRAND-TEMPLATE.md`. Copy it, fill every part, and delete the placeholder text.

- Write the version line first: `**Plan version X.Y · YYYY-MM-DD · name**`. Use a real date.
- Under `## Genes`, add one `### G<n> name` heading per gene. A gene is one user-visible capability.
- Under each gene, add one paragraph per codon, in order: `**G<n>.<m> Title.** The claim. Proof: the proof.` Number the codons 1, 2, 3 with no gaps.
- A codon that depends on another says `Needs: G<n>.<m>.`
- A retired codon stays in place: `**G<n>.<m> Removed in plan X.Y:** the reason.`
- Under `## Invariants`, add one paragraph per rule that must hold everywhere: `**INV<n> Title.** The rule. Proof: the proof.`
- Write one invariant titled `Made with`. It names the programming language and its oldest version, the libraries, or none, the test command, typed from the project's folder, and the folder it reads. For a thing without code, name the kind of file in place of the language (a flyer: HTML, a list: CSV), and where no test fits, the check done by hand in place of the test command. Choose them for the thing the person wants: a page, a game, a book and a program each need their own. Look first whether this computer has them, and propose them with the plan. Ask only where the choice changes what the person must install or how they use the result. Its proof opens the files and fails on another language, or on a library that is not named.
- Under `## Milestones`, name the genes that land together.
- Under `## Open questions`, write a numbered list. Each item ends with `ASSUMES:` and the assumed answer.
- Keep a CHANGELOG.md beside the strand. Its newest entry is `## Plan X.Y` and must match the version line.
- If the strand carries its own rules for builders, for agents that read the strand without a transcript, say that each gene is built from its codons and the strand's invariants.

Every codon names one proof. A proof is a test named `test_G<n>_<m>_<what>`, an eval folder named `evals/cases/g<n>-<m>-<what>/`, or the words `by hand`. Use `by hand` only where no command can decide. Whether a page, a program, a text or a file holds what the codon says is decided by a test that opens or runs it. A strand whose proofs are all by hand proves nothing before the person does the work: write the tests. An invariant names `test_INV<n>_<what>` or `by hand`.

## The Codon Test

Ask of every codon: "Could a builder build something other than what I meant from these words?" If the answer is yes, rewrite the codon. Then ask again, until the answer is no.

The vague words that `--lint` flags are: `should, appropriate, as needed, etc., robust, user-friendly, fast, simple, easy, properly, reasonable, various, nice, clean`.

Replace each vague word with the thing it hides: a number, a name, a list, or a test that can fail.

A codon that adds code names the file the code goes in. It also says how its proof runs the code: a command to run, or a function to call. A codon whose output is text gives that text exactly.

An eval case folder alone proves nothing. It stays proven after the thing it measured changes. So a codon proven by an eval case also names a test. That test reads the case's newest results file: the one with the latest finish time recorded inside it, never chosen by file name or file time. The test fails when the measured skill text or description, the case's inputs, or the run count differ from the files as they are now.

Source: *God Is a Vibe Coder*, ch. 8. The idea: if a machine could misread it, it is not finished.

A codon whose proof is a run names its world before any code is written: the machine it runs on (a stock virtual machine, or a fresh test account on a Mac) and the measure (a listing of the home before and after, an exit code, or the lines shown). A test written from the builder's belief passes; the first run on a machine the builder did not set up is what fails.

## Strand Bloat

Bloat is detail that no builder needs. Exact colours, cases that never happen, and the story of how an idea came up are bloat. Leave them out unless the want names them.

Source: *God Is a Vibe Coder*, ch. 8. The opposite failure of the Codon Test.

## Sizing codons

A codon holds one claim and one proof, in at most 80 words. Code spans do not count toward the words. `--lint` counts the rest of each codon and flags any codon over 80.

A cheaper builder gets smaller codons. The longer a plan, the more errors a cheap builder makes, so the unit must be small enough for its proof to catch them. If a codon goes over 80 words, split it into two codons, each with its own proof.

## Open questions

An open question is a point the plan does not answer yet. Each item is numbered and ends with `ASSUMES:`, the answer that the build may use for now. The plan owner confirms or changes the assumption. A builder does not decide an open question that changes behaviour. It writes the question down and brings it to the plan owner.

Builders see codons, never the open questions. If an ASSUMES bounds what a codon does, that assumption is also written into that codon.

## The cheap-model read-through

Before CP2, the cheapest available model reads the whole strand as a literal builder. It uses `assets/READTHROUGH-PROMPT.md`. The cheapest model is the one with the lowest published price per output token among the models the user's tool offers.

Every question the read-through raises is either answered in the plan, or recorded as an open question with `ASSUMES:`. Nothing is left unrecorded.

Each item the read-through raises gets one row in `helix/readthrough.md`. A row names the item, its codon, and one action: fixed, defined, narrowed or open question. Check each item against the code or the want before you change the plan, because an item can itself be wrong. On a large strand this pass can take hours, so plan it as its own step.

## Changing the plan

A defect found in any later phase changes the strand first, by a plan change, before anything is rebuilt. These are the plan-change rules:

1. A plan change is its own commit (or pull request), titled 'Plan: <what changes>', touching only the strand and CHANGELOG.md.
2. It says which codons change and why.
3. Version 0.x is the vision; 1.0 adds genes and codons; 1.x adds or clarifies; a change to a principle is 2.0.
4. Codons are never renumbered; a removed codon stays in place, marked removed, with the reason.
5. Every plan change goes to the strand's plan owner for review before any build follows it.

## Strand in arrears

Use this section when the code exists before the strand.

- Check every codon against the code as it is now, never from memory.
- Map each existing test to the codon it proves.
- Rename the test to its codon's name by changing only its `def` line. Make the renames in a commit of its own. Prove that commit with the same collected test count before and after, and a diff that touches only `def` lines.
- Write behaviour that has no test as an open codon. Give its title the suffix ` (open)`.

Apply the Codon Test to existing test names too. A test whose name claims more than its body checks is a hollow proof. Narrow its codon to what the test checks, or rename the test to say what it checks. Write the rest as an open codon.

## The codon check

CP2 needs the codon check to pass. Run it from the project's folder, where `<skill folder>` is the folder that holds `SKILL.md`. On Linux and macOS:

    python3 <skill folder>/scripts/codon_check.py DNA-STRAND-MASTER-PLAN.md

On Windows, in PowerShell:

    $env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python <skill folder>/scripts/codon_check.py DNA-STRAND-MASTER-PLAN.md

On Windows, in Git Bash:

    PYTHON_MANAGER_AUTOMATIC_INSTALL=0 python <skill folder>/scripts/codon_check.py DNA-STRAND-MASTER-PLAN.md

Each Windows line sets `PYTHON_MANAGER_AUTOMATIC_INSTALL` to 0 first, in its own shell's form: where only the Python install manager is there and no Python, a `python` line without it installs a Python by itself. With it, the manager installs nothing, and the line does not run.

The check prints one line for each finding. It exits with 0 when there is none, 1 when there are findings, and 2 when a file cannot be read. It only reads files. The check did not run when, on Windows, it answers "Python was not found" (only the Store's alias answered), or when it ends with any code but 0, 1 or 2: it found neither findings nor none. Then open no Store, and use By hand below. Before By hand, if `python` answered "Python was not found" and `py` is there, type the same line once more with `py -3` in place of `python`, the setting kept: an installer can leave python.exe off PATH and `py` on it.

## By hand

Use this section when the script cannot run. `codon_check.py` has no list of named checks, so each rule is listed here. Record each by-hand check as one line in `docs/PROOFS.md`: the codon ID, the date, who did it, and the evidence file.

### G1.1 Version line

Find the first line that starts with `**Plan version `. It must read `**Plan version X.Y · date · name**`, with numbers for X and Y and a date written YYYY-MM-DD. No such line is a finding.

### G1.2 Gene headings

Each `### G<n> name` heading must sit under a heading above it, of level 1 or 2, whose text contains the word "Genes". No two gene headings may share a number.

### G1.3 Codon paragraphs

A paragraph that starts `**G<n>.<m> ` must take one of two forms: `**G<n>.<m> Title.**` (the title has no asterisk), or `**G<n>.<m> Removed in plan X.Y:** reason`. It must sit under the `### G<n>` heading with the same number.

### G1.4 Proofs

Each live codon, one not marked removed, must have the word `Proof:` and, after it, a test name, an `evals/cases/` folder, or the words `by hand`.

### G1.5 Invariant proofs

Each paragraph that starts `**INV<n> Title.**` must contain `Proof:`.

### G1.6 Numbering

In each gene, the codon numbers in file order must be 1, 2, 3 with no gap and no repeat. Removed codons count. The invariant numbers, in file order, must be 1, 2, 3 with no gap and no repeat.

### G1.7 Names exist

Every `G<n>`, `G<n>.<m>` and `INV<n>` named in the prose must exist: a gene heading, a codon paragraph (removed ones too), or an invariant paragraph. Skip fenced code blocks and code spans.

### G1.8 Needs

A `Needs:` list in a codon names codons as `G<n>.<m>`, up to the first full stop that is followed by a space or the end of the line. The list must name at least one codon, and each named codon must exist. Follow the chain of Needs from codon to codon. If it comes back to a codon already on the path, that is a loop and a finding.

### G1.9 Scheduling

Each gene number must appear, as `G<n>` or `G<n>.<m>`, under a heading whose text contains "Milestones" or "Open questions". The sub-headings under that heading count.

### G1.10 Assumptions

Under `Open questions`, each numbered item (a line that starts with a number and a full stop) must contain `ASSUMES:`. The item runs until the next numbered item or the next heading.

### G1.11 Changelog

If CHANGELOG.md sits in the same folder as the strand, its first line that starts with `## Plan X.Y` must give the same X.Y as the version line. No such line is a finding. If there is no CHANGELOG.md, this check is skipped.

### G8.2 Proofs

Run this with the repository folder that holds the tests and evals. Each live codon and each invariant needs one of these:

- A test function whose name is the item's name, followed by nothing or by an underscore and more text. `test_G4_2` and `test_G4_2_template` both prove G4.2. `test_G4_20` does not.
- For a codon, a folder under `evals/cases/` named `g<n>-<m>-<what>`.
- A folder named in the codon's Proof clause, under `evals/cases/`, that exists in the repository.
- A line in `docs/PROOFS.md` with the item ID, a date, who did it, and an evidence file as the last field. The evidence file must exist inside the repository.

When you look for test functions, skip folders named `fixtures`, because their tests prove the scripts, not the plan.

### G8.3 Lint

Read the codon paragraphs only. Skip code spans.

- Look for each vague word in the list above. Match whole words, ignore case, and treat a word with a space in it as the same words with one or more spaces. Each match is one warning.
- Count the words in the codon, skipping code spans. A count over 80 is one warning.

A lint warning is a fix to make, not an error to hide.

### G8.9 Open codons

An open codon (its title ends with ` (open)`) with no proof is listed as planned, not counted as missing. An open codon with a proof is listed as still marked open.

### G8.10 Unpinned eval proofs

For each codon or invariant whose only proof is an eval case folder, with no test named for it and no `docs/PROOFS.md` line, write one warning: `lint line <n>: <ID> is proven only by an eval folder; add a test that pins what it measured`. Open codons are skipped.

### Wording rules

Words about the method follow these rules. Read every Markdown file, skipping text in code spans and code blocks, and look for each phrase below as whole words, in any case. A phrase found is rule INV1:

- Say "modeled on how life builds". Never claim priority: no `the first to`, no `first ever`.
- Never claim sameness with biology: no `identical to`, no `the same algorithm`.
- Never claim a natural law: no `a law of`, no `law of nature`.
- Never write `the ribosome reads the DNA`. The builder reads a working copy of one gene: the transcript.
