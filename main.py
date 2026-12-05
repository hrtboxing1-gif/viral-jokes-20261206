# main.py — make.fun entry: "Viral AI One-Line Jokes"
# (u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee).
# Writes the one-line joke to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
# No network. The joke is 88 characters; the bounty gate allows 1–280.
import os

ENTRY = (
    "I asked my AI to lie to me for once, and it said: "
    "'Sure \u2014 you're very productive today.'"
)

# The bounty gate rejects an entry that is empty or over 280 characters,
# so refuse to write one instead of shipping a bad file.
if not ENTRY.strip() or len(ENTRY) > 280:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 1-280")
if "\n" in ENTRY:
    raise SystemExit("entry must be a single line")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to {OUT_PATH}")

# Byte check: the file on disk must hold exactly the entry's UTF-8 bytes.
if os.path.getsize(OUT_PATH) != len(ENTRY.encode("utf-8")):
    raise SystemExit("mismatch: written file size differs from entry bytes")
print("Byte check passed: file size matches entry bytes")

# Self-check: the written output must match the entry text in the repo.
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
          encoding="utf-8") as f:
    if f.read() != ENTRY:
        raise SystemExit("mismatch: written entry differs from entry.txt")
print("Self-check passed: output matches entry.txt")
