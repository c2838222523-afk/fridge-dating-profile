"""Write the fridge's one-line dating profile to /output/entry.txt.

Revision notes: v1 listed the fridge contents but had no punchline.
v2 leads with the dating-profile hook ("Swipe right if you like
commitment"), keeps the specific observations (four open mustards,
one egg, March leftovers called "probably fine"), and lands the joke
on the contrast: he ghosts groceries, never condiments. The sign-off
keeps the appliance's voice. 174 characters, inside the 200 limit.
"""
import os

LINE = (
    "Swipe right if you like commitment: four open mustards, one egg, "
    "and leftovers from March he still calls 'probably fine' — he ghosts "
    "groceries, never condiments. — His fridge"
)

assert 1 <= len(LINE) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
