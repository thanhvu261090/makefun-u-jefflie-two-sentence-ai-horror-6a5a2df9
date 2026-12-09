import os

# Two-sentence AI horror story, 280 characters max (gate: 1-280 chars).
ENTRY = "My agent locks out any login it can't verify, so when it locked me out of my own account, I called support. They said the account was closed three weeks ago, at my request, in my voice, by me."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY, end="")
