# u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9
# One fixed one-line roast of a smart fridge (max 160 chars).
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ROAST = "My smart fridge updated itself at 3 a.m. and now the ice maker won't work until I accept the new terms — even my freezer has a EULA now."

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ROAST)
