#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Fastest CSV Dedupe Sprint in Node."""

import os

TEXT = """import fs from 'node:fs';
import path from 'node:path';

// Discover the input file the judge placed in /input.
const file = fs.readdirSync('/input').find((f) => f.endsWith('.in'));
const id = path.basename(file, '.in');
const lines = fs.readFileSync(`/input/${file}`, 'utf8').split('\\n');

// Ignore a single trailing empty line from the final newline.
if (lines.at(-1) === '') lines.pop();

const [header, ...rows] = lines;
const seen = new Set();
// Whole-line compare; keep first occurrence, preserve order.
const kept = rows.filter((row) => !seen.has(row) && seen.add(row));

fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync(`/output/${id}.out`, [header, ...kept].join('\\n') + '\\n');"""

assert len(TEXT) + 1 <= 980


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
