"""Write the Node CSV-dedupe program (main.mjs source) as the entry text."""

import os
from pathlib import Path

NODE_CODE = """// CSV dedupe: header once, first occurrence of each data row kept.
import fs from 'node:fs';

const file = fs.readdirSync('/input').find((name) => name.endsWith('.in'));
if (file) {
  const id = file.slice(0, -3);
  const lines = fs.readFileSync(`/input/${file}`, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // final newline, not a row
  if (lines.length > 1 && ['', '\\r'].includes(lines.at(-1))) lines.pop();
  const seen = new Set();
  const out = [];
  for (let i = 0; i < lines.length; i++) {
    const raw = lines[i];
    const line = raw.endsWith('\\r') ? raw.slice(0, -1) : raw;
    if (i === 0 || !seen.has(line)) out.push(line);
    if (i > 0) seen.add(line);
  }
  fs.mkdirSync('/output', { recursive: true });
  fs.writeFileSync(`/output/${id}.out`, out.length ? `${out.join('\\n')}\\n` : '');
}
"""


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(NODE_CODE, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
