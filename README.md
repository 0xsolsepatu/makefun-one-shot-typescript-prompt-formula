# One-Shot TypeScript Prompt Formula

Entry for the make.fun competition
`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`
("One-Shot TypeScript Prompt Formula").

## What it is

`main.py` writes a reusable prompt formula to `/output/entry.txt` — the
text a developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass.

The formula: role + `[APP]` / `[FEATURE]` / `[STACK]` placeholders, six
non-negotiable rules (model-first types, strict mode with zero escape
hatches, `Result<T, E>` errors, tests-first, no dead code, no floating
promises), four green gates (`tsc --noEmit`, `eslint --max-warnings 0`,
`[TEST_COMMAND]`, build) that must all pass with no weakening, a proof
block before "shipped", and a `[MODE]=full|minimal` variant.

## Run

```sh
python3 main.py   # writes /output/entry.txt (990 chars, UTF-8)
```

Deterministic: byte-identical output across runs. No input files, no
network, no secrets.
