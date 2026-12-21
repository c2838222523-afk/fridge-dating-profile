"""Write the fridge's one-line dating profile to /output/entry.txt."""
import os

LINE = (
    "Swipe right: he owns three mustards, one egg, and leftovers "
    "from March he still calls 'probably fine'. - His fridge"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
