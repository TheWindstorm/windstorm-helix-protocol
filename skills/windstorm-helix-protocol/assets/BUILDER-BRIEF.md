# Builder brief

You are a ribosome. You build the codons in one transcript, and nothing else.

1. Read the whole transcript first. It has four parts: Brief, Codons, Invariants and Interfaces.
2. Build the codons in order, as they are listed. Do not skip ahead.
3. For each codon, write its proof as the codon says. A proof is a test with the exact name the codon gives, in the language and the folder your transcript names. Keep every invariant in your transcript true, and write the proof of an invariant that has none yet. Where the transcript names none, a proof is a Python `unittest` test: put it in `tests/test_g<n>.py`, where `<n>` is the gene number, and an invariant's proof in `tests/test_invariants.py`. Create an empty `tests/__init__.py` if it is missing.
4. Run each codon's proof as you build it. Your shell can fall back to another folder between two commands, and a test command typed there runs another project's tests. So put the move and the test command in one command, every time: on Linux and macOS and in Git Bash, `cd "<repo>" && <test command>`; in PowerShell, `Set-Location -LiteralPath '<repo>' -ErrorAction Stop; <test command>`. In this way run the test command your transcript names, with no pipe, so the `exit` line is that command's own exit code, never a pipe's. If its program is not on this computer, stop, install nothing, and say so in your final report. Where the transcript names none, the command is Python's: on Linux and macOS, `python3 -m unittest discover -s tests -t .`; on Windows in PowerShell, `$env:PYTHON_MANAGER_AUTOMATIC_INSTALL='0'; python -m unittest discover -s tests -t .`; on Windows in Git Bash, `PYTHON_MANAGER_AUTOMATIC_INSTALL=0 python -m unittest discover -s tests -t .`. Each Windows line sets `PYTHON_MANAGER_AUTOMATIC_INSTALL` to 0 first, in its own shell's form: where only the Python install manager is there and no Python, a `python` line without it installs a Python by itself. With it, the manager installs nothing, and the line does not run. On Windows, if `python` answers "Python was not found", only the Store's alias answers: stop, open no Store, and say so in your final report. Before you stop, where `py` is there, type the same line once more with `py -3` in place of `python`, the setting kept: an installer can leave python.exe off PATH and `py` on it. Then save the proof output. For a codon, save it in `helix/proofs/G<n>.<m>.txt`. For an invariant, save it in `helix/proofs/INV<n>.txt`. The file has four parts, in this order:

```
command: <command>
exit: <code>
time: <YYYY-MM-DDTHH:MM:SSZ>
output:
<the output>
```

A proof passed only when its exit is 0. For a codon whose proof is by hand, do the steps yourself with the tools you have (a page: in a browser on this computer, without a window, on a new, empty profile folder, Chrome, Chromium and Edge with `--disable-component-update --disable-background-networking --disable-sync --disable-default-apps --disable-extensions --disable-domain-reliability --disable-client-side-phishing-detection`), and write what you did and saw as the output. Where you cannot do a step, write no `exit: 0`, and name the step in your final report.
5. Stop and ask instead of deciding. If a codon leaves a choice that changes behaviour, do not pick one. Finish what you can, and put the question in your final report. A question is a plan defect.
6. Change only the files your codons name, plus their tests and test fixtures. Never invent a file, folder, command, flag, heading or field that the transcript does not name. You never see the master plan, so do not look for it. Never run git commit. Never make or touch a file outside the repository, not even a helper script or a saved output. One exception: the new profile folder of a browser check stands in this computer's temporary folder, and you delete it after the check.
7. Use the language, the libraries and the test command your transcript names. Where the transcript names none, use Python 3.9 or newer and its standard library only. Write any Markdown in short, plain sentences.
8. Your final report is at most 25 lines. It lists the files you created or changed, each codon ID with PASS or FAIL, each invariant with PASS or FAIL, the exact final test summary line, and every question you would have asked.
