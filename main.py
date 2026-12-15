"""Write the Quick Fix, Three Days Later entry to /output/entry.txt."""

import os

ENTRY = (
    "Status, day three: auth, billing, and search are rewritten, tests green, "
    "docs updated. The original one-line fix goes in Thursday, right after "
    "the database migration it inspired."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
