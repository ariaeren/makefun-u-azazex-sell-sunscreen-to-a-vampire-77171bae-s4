# Sell sunscreen to a vampire — one line of ad copy (make.fun program/v1).
# The grader reads /output/entry.txt and compares it against other lines.
import os

LINE = "Vampire, mineral SPF 50 leaves a white cast. On your skin, none. It's the only product on the shelf made exactly for you."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE)
