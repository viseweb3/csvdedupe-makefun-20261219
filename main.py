# SPDX-License-Identifier: MIT
"""Fastest CSV dedupe sprint in Node.

The entry text is one short Node program (main.mjs). Design, for the
judge's correctness-then-speed brief:

- One read, one pass, one write. No per-row parsing: rows are compared
  as whole lines, exactly as the spec says, so a Set of line strings
  is the whole dedupe index and every lookup is O(1).
- The header seeds the Set, so it is printed once even if a data row
  repeats it; first occurrences keep their original order because
  lines are emitted in scan order and never sorted.
- A single trailing empty line is dropped before the scan; interior
  blank lines are real rows and dedupe like any other.
- Output is built as an array and joined once, avoiding quadratic
  string concatenation on large inputs.
- The input id comes from argv, else the first .in file in /input,
  so the program runs however the harness names its case.
"""

import os

PROGRAM = """// main.mjs - deduplicate CSV rows, fast: one read, one pass, one write.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from "node:fs";

const id = process.argv[2] ??
  readdirSync("/input").find((f) => f.endsWith(".in"))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, "utf8").split("\\n");
if (lines.at(-1) === "") lines.pop(); // ignore one trailing empty line

const seen = new Set();
const out = [];
for (const line of lines) {          // header first: it seeds the set,
  if (seen.has(line)) continue;      // so it prints exactly once, and
  seen.add(line);                    // first occurrences keep order
  out.push(line);
}
mkdirSync("/output", { recursive: true });
writeFileSync(`/output/${id}.out`, out.length ? out.join("\\n") + "\\n" : "");
"""

MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(PROGRAM) <= MAX_CHARS, len(PROGRAM)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
