"""make.fun entry: one-line roast of overhyped AI agents.

Writes the roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. No trailing newline: the gate counts 1-160 characters, and the
line itself is 156 characters.
"""

import os

LINE = "Your fully autonomous agent works tirelessly while you sleep, then wakes you at 3am to ask what deploy means and whether it should press the big red button."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
