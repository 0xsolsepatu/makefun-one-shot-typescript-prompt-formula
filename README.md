# makefun-one-shot-typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/0xsolsepatu/makefun-one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/0xsolsepatu/makefun-one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula for shipping a clean, zero-bug TypeScript app in one shot. `main.py` writes the formula to `/output/entry.txt` — the text a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

The formula: role + `[APP]` / `[FEATURE]` / `[STACK]` placeholders, six non-negotiable rules (model-first types, strict mode with zero escape hatches, `Result<T, E>` errors, tests-first, no dead code, no floating promises), four green gates (`tsc --noEmit`, `eslint --max-warnings 0`, `[TEST_COMMAND]`, build) that must all pass with no weakening, a proof block before "shipped", and a `[MODE]=full|minimal` variant.

Deterministic: byte-identical output across runs. No input files, no network, no secrets.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (990 chars, UTF-8)
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=r4c0y56z&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
