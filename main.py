"""Entry for the make.fun bounty "One-Shot TypeScript Prompt Formula".

Writes the reusable one-shot prompt formula to entry.txt.
"""

import os

# Placeholders in {BRACES} are filled in by whoever reuses the formula.
ENTRY_TEXT = 'ROLE: You are a senior TypeScript engineer. Build {APP} for {USERS} on {STACK} in ONE pass.\nSTACK RULES: strict mode on; no `any`, `as`, `@ts-ignore`, no non-null assertion without a comment proving it safe. Types first: define every interface and discriminated union before the logic. Errors are values: return Result<T, E>; never throw across a module boundary; validate all external input at the edges with {VALIDATOR}.\nSTRUCTURE: small pure functions, one job each; no file over {MAX_LINES} lines; no dead code or TODOs.\nTESTS: {TEST_RUNNER} tests beside each module covering the happy path, an edge case and a failure case per public function.\nFINISH LINE: do not call it done until you have run in order and pasted the output of: 1) `tsc --noEmit` zero errors; 2) `{LINT_CMD}` zero warnings; 3) full test suite all green; 4) `{BUILD_CMD}` succeeds. If any step fails, fix the root cause and restart from step 1. End with a summary: files created, decisions, and the four outputs as proof.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(out_path)


if __name__ == "__main__":
    main()
