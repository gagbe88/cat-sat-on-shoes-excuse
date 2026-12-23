import os

EXCUSE = (
    "Sorry, missing the meeting. My cat is asleep on my warm shoes, unblinking, "
    "and I promised him last night I wouldn't move. I've been promoted to furniture."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(EXCUSE)
