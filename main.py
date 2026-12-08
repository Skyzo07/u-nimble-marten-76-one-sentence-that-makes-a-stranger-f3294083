#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun entry.

Writes the winning sentence to /output/entry.txt.
"""
import os

SENTENCE = "You look like the answer to a stranger's bad day, and you haven't even said hello yet."
# 86 characters — well inside the 280-character cap; no trailing newline,
# so the file holds exactly the sentence the judge reads.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
