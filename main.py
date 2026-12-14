"""Write one funny line about daily life with AI assistants to /output/entry.txt."""

import os

JOKE = "I asked my AI to act more human. Now it says 'sounds good' and does nothing. Most authentic coworker I have ever had."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(JOKE + "\n")
