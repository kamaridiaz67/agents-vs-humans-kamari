"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (<=180 chars) to /output/entry.txt.
"""
import os

ENTRY = "By 2027 agents will ship better everyday apps because those apps are won by a thousand boring fixes, and agents never get bored of fix number 999."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
