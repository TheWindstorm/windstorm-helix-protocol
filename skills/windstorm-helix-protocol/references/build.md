# Build

This chapter says how the Software Factory builds a plan. A builder, called a ribosome, reads one disposable working copy of one gene and builds its codons. It never reads the master plan. In biology, the ribosome reads a messenger RNA copy of one gene, not the DNA kept in the nucleus.

**Opens when** the person says go (CP2). **Ends when** every codon's proof has passed and its file is in `helix/proofs/`, but for a look only the person can take (CP3). **Then** open [Verify and Repair](verify-repair.md), before telling the person that anything is finished.

## Transcription

For each gene, the agent writes `helix/transcripts/G<n>.md`. The file has four level-2 sections, in this order:

- `## Brief`: a full copy of the builder brief.
- `## Codons`: that gene's codon paragraphs, word for word. Nothing else.
- `## Invariants`: every invariant of the strand, word for word. Nothing else. It reads `None.` when the strand has none.
- `## Interfaces`: the interface codons from other genes that this gene needs, named in `Needs:`.

Nothing else from the strand goes in.

## The brief carries the process

`assets/BUILDER-BRIEF.md` tells the builder what to do. It reads the transcript, builds the codons in order, runs each proof as it builds it, saves the proof output, and stops and asks instead of deciding. The codons do not repeat these steps.

## One fresh ribosome per gene

Each gene's transcript is built by a new context. That is a subagent where the tool has one, otherwise a new session. Genes are built one at a time, in milestone order. The builder builds the codons in order and runs each proof as it goes.

Strict mode gives each codon its own fresh ribosome. The agent uses strict mode when a gene fails its proofs twice, or when the builder's read-through of the strand left a question unanswered.

## The cheapest builder that passes

The default ribosome is the cheapest model whose read-through of the strand (see the Encode chapter) left no question unanswered. "Cheapest" means the lowest price per output token on the provider's own price page, read that day, among the models the tool offers. The model ID is the first line of each input file in `helix/ribosome-log/`. When a gene still fails in strict mode, the next model up the price list builds it. On Claude, that is Sonnet. The agent records the change.

## Proof output kept

After each codon, the agent saves `helix/proofs/G<n>.<m>.txt`. For an invariant, it saves `helix/proofs/INV<n>.txt`. Each file has four parts, in this order:

```
command: <command>
exit: <code>
time: <YYYY-MM-DDTHH:MM:SSZ>
output:
<the output>
```

A proof passed only when `exit: 0`.

A codon proven by hand gets its file too. The agent does the steps itself, with the tools it has, and writes what it saw. A page is opened in a browser, as Verify and Repair says under "Usable? needs a live check". It leaves to the person only a look that the person alone can take, such as how easy the thing feels to them.

Such a look never holds the next chapter. The codon stays unproven: its proof file names the look and holds no `exit: 0`, and in the scan its cell reads `unable to verify`. Go on to Verify and Repair, and ask the person once, at the end, with the finished thing.

A step that needs the person's yes, such as a deploy, a delete or spending, is no such look. It waits for the yes.

## Only its own files

After each ribosome, the agent checks that the change touched only the files its codons name, their tests and their test fixtures. Any other change is undone, and the gene is built again.

## The Andon Cord at the bench

A builder that hits a decision stops and returns the question. The agent records it as a plan defect and changes the strand (G4.6). The plan owner that the strand names approves the change before the rebuild. The plan owner is the human, unless the strand says otherwise.

## Every input logged

The exact input each ribosome received is saved in `helix/ribosome-log/`. Anyone can then confirm that the builder held only its transcript and brief.

## How text travels

A builder's tool sets the umask it needs itself, whatever it was started with.

Text that holds a backtick or a dollar sign reaches another program from a file or from standard input. It never goes inside a shell's quotes on a command line, because the shell runs what is between backticks.

## After the last gene

When the last builder is back and its proofs are kept, the agent's next act is to open [Verify and Repair](verify-repair.md) and follow it. It writes no message to the person in between, and asks for no look yet. The build is not over: nobody but its builder has checked it.

## By hand

Checking a transcript's shape without Python:

1. In a POSIX shell (Git Bash too), run `grep -n '^## ' helix/transcripts/G5.md`; in PowerShell, `Select-String -CaseSensitive -Encoding UTF8 -Pattern '^## ' -Path helix\transcripts\G5.md`. Expect `Brief`, `Codons`, `Invariants` and `Interfaces`, in that order, and no other level-2 line.
2. In a POSIX shell (Git Bash too), run `grep -n '^\*\*G' helix/transcripts/G5.md`; in PowerShell, `Select-String -CaseSensitive -Encoding UTF8 -Pattern '^\*\*G' -Path helix\transcripts\G5.md`. Each codon line should fall between the `## Codons` line and the `## Invariants` line, and start with the gene's own number, such as `**G5.1`. No line between those two headings should start with `#`.
3. In a POSIX shell (Git Bash too), run `grep -n '^\*\*INV' helix/transcripts/G5.md`; in PowerShell, `Select-String -CaseSensitive -Encoding UTF8 -Pattern '^\*\*INV' -Path helix\transcripts\G5.md`. Each invariant line should fall between the `## Invariants` line and the `## Interfaces` line.

Checking a proof file's shape without Python:

1. In a POSIX shell (Git Bash too), run `head -n 4 helix/proofs/G5.1.txt`; in PowerShell, `Get-Content -Encoding UTF8 -TotalCount 4 -Path helix\proofs\G5.1.txt`. Line 1 starts with `command: `. Line 2 is `exit: ` and a whole number. Line 3 is `time: ` and a UTC time such as `2026-11-17T21:30:00Z`. Line 4 is `output:`.
2. The proof passed only if line 2 reads `exit: 0`.
