"""Write the JSON cleanup program (Node.js 22) to /output/entry.txt."""

import os

ENTRY = r'''// JSON Cleanup Sprint - Node.js 22, standard library only.
// Reads a JSON array from stdin, keeps the first record per id,
// sorts by ascending numeric id, writes only the result to stdout.
import { readFileSync } from "node:fs";

const input = readFileSync(0, "utf8").trim();
const records = input === "" ? [] : JSON.parse(input);

// One pass: the Map indexes ids already kept, so the first record
// for an id wins; later duplicates, whatever they carry, drop.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Records stay whole, so every field survives. Compare ids
// directly, never subtract: subtracting large safe integers can
// leave the safe range; < and > stay exact, negatives included.
const result = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(result) + "\n");
'''


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
