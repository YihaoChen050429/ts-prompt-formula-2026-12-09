#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula entry generator.

Writes a reusable prompt formula to output/entry.txt locally
and to /output/entry.txt in the make.fun sandbox.
"""

import os
import sys


def ts_formula():
    """Return the formula text.

    Role, strict typing, tests first, build and lint gate,
    then proof - a formula a senior engineer would trust.
    """
    role = "You are a senior TypeScript engineer."
    goal = " Build one clean, zero-bug app in a single pass from"
    goal += " the spec below, with no placeholders and no TODOs."
    typing = " Strict typing everywhere: no any, no unknown casts,"
    typing += " no escape hatches; every function has typed inputs"
    typing += " and outputs, every error is handled, not swallowed."
    tests = " Write tests first for the happy path and the two"
    tests += " most likely failures, run them, and fix until green."
    gate = " Then run build and lint; do not call it shipped"
    gate += " until both pass with zero warnings."
    proof = " Finally show proof: test output, build output, and"
    proof += " the exact commands you ran."
    adapt = " Placeholders: [APP], [FEATURES], [DATA] - fill them"
    adapt += " from the spec, never invent features."
    return role + goal + typing + tests + gate + proof + adapt


def main():
    text = ts_formula().strip()
    if not text:
        print("empty entry", file=sys.stderr)
        return 1
    for path in ("output/entry.txt", "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            continue
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
