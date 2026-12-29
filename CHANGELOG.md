# Changelog

## 0.5.1 (2026-12-29)

The first public version. It holds the whole playbook: Conduct, Encode, Build, Verify and Repair, Replicate, with its check scripts and its way out.

- The person says in one sentence what they want built. The agent says it back, asks a few short questions, writes a plan in small steps, each with its own proof, and builds nothing before the person says go.
- After the go it takes every step to the last check by itself. Checking ends after three rounds at most, with the known limits named.
- The plan names the language, the libraries and the test command that fit the thing: a page, a game, a book. The builder uses those.
- What only the person can judge is asked once, at the end. Until they have looked it says "built", not "finished".
- The uninstall script prints the steps that take the copy away. It deletes nothing itself.

What it does not do well yet: [docs/KNOWN-0.5.1.md](docs/KNOWN-0.5.1.md).

## Plan 1.171 (2026-12-26)

- The DNA Strand Master Plan as it stands for 0.5.1. Its earlier versions are in the repository the skill is built in.
