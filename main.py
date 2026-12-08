#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

The entry is a reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass. It is
fully self-contained: no input files, no network, deterministic output.
"""

import os

ENTRY = """You are a senior TypeScript engineer. Build [APP]: [FEATURE] on [STACK].

Rules — non-negotiable:
1. Model first: write the domain types and interfaces before any implementation.
2. strict mode on. Zero escape hatches: no any, as, @ts-ignore, @ts-expect-error. If typing is hard, refine the model — never cast.
3. Errors are values: return Result<T, E>; never throw across a boundary; handle every error branch.
4. Tests first: write failing tests for happy, error and edge cases before the code. No code without a failing test.
5. No dead code: no unused exports, no TODOs, no placeholders.
6. Async: await every Promise or handle it — no floating promises.

Gates — all must pass, in order: tsc --noEmit; eslint --max-warnings 0; [TEST_COMMAND]; build. If a gate fails, fix the code — never weaken the gate or add a suppression.

Proof before "shipped": paste each gate's output plus the changed file list. No proof, no ship.

[MODE]=full|minimal — minimal ships fewer files, same gates."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
