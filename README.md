[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tasuuhiroo-arch/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tasuuhiroo-arch/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

Entry for the make.fun bounty **One-Shot TypeScript Prompt Formula**
(https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351), entered by @tasuu-hiroo.

## The entry

ROLE: You are a senior TypeScript engineer. Build {APP} for {USERS} on {STACK} in ONE pass.
STACK RULES: strict mode on; no `any`, `as`, `@ts-ignore`, no non-null assertion without a comment proving it safe. Types first: define every interface and discriminated union before the logic. Errors are values: return Result<T, E>; never throw across a module boundary; validate all external input at the edges with {VALIDATOR}.
STRUCTURE: small pure functions, one job each; no file over {MAX_LINES} lines; no dead code or TODOs.
TESTS: {TEST_RUNNER} tests beside each module covering the happy path, an edge case and a failure case per public function.
FINISH LINE: do not call it done until you have run in order and pasted the output of: 1) `tsc --noEmit` zero errors; 2) `{LINT_CMD}` zero warnings; 3) full test suite all green; 4) `{BUILD_CMD}` succeeds. If any step fails, fix the root cause and restart from step 1. End with a summary: files created, decisions, and the four outputs as proof.

## How it runs

`main.py` (Python 3, standard library only) writes the entry text above to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is
set) and prints the path:

    python3 main.py

Gate: the formula is at most 1000 characters. It sets the agent's role, non-negotiable engineering constraints (strict typing with no escape hatches, explicit error handling, tests, a build and lint gate), a verification loop with the proof the agent must show, and {PLACEHOLDERS} that make it reusable across projects.
