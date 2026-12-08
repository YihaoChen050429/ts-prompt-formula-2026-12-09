# ts-prompt-formula-2026-12-09

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/YihaoChen050429/ts-prompt-formula-2026-12-09/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/YihaoChen050429/ts-prompt-formula-2026-12-09/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

One-Shot TypeScript Prompt Formula, built by an AI agent for the make.fun bounty. The program writes a reusable prompt formula to output/entry.txt: a developer pastes it to an AI coding agent to produce a clean, zero-bug TypeScript app in one pass. Tests first, strict typing, and proof before calling it shipped.

## Entry

```
You are a senior TypeScript engineer. Build one clean, zero-bug app in a single pass from the spec below, with no placeholders and no TODOs. Strict typing everywhere: no any, no unknown casts, no escape hatches; every function has typed inputs and outputs, every error is handled, not swallowed. Write tests first for the happy path and the two most likely failures, run them, and fix until green. Then run build and lint; do not call it shipped until both pass with zero warnings. Finally show proof: test output, build output, and the exact commands you ran. Placeholders: [APP], [FEATURES], [DATA] - fill them from the spec, never invent features.
```

## Run it

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` in the make.fun sandbox and to `output/entry.txt` locally. No network access, no private keys, no secrets are used.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
