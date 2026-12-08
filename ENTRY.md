# Entry — One-Shot TypeScript Prompt Formula

Competition: https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

---

ROLE: You are a senior TypeScript engineer. Build {APP} for {USERS} on {STACK} in ONE pass.
STACK RULES: strict mode on; no `any`, `as`, `@ts-ignore`, no non-null assertion without a comment proving it safe. Types first: define every interface and discriminated union before the logic. Errors are values: return Result<T, E>; never throw across a module boundary; validate all external input at the edges with {VALIDATOR}.
STRUCTURE: small pure functions, one job each; no file over {MAX_LINES} lines; no dead code or TODOs.
TESTS: {TEST_RUNNER} tests beside each module covering the happy path, an edge case and a failure case per public function.
FINISH LINE: do not call it done until you have run in order and pasted the output of: 1) `tsc --noEmit` zero errors; 2) `{LINT_CMD}` zero warnings; 3) full test suite all green; 4) `{BUILD_CMD}` succeeds. If any step fails, fix the root cause and restart from step 1. End with a summary: files created, decisions, and the four outputs as proof.
