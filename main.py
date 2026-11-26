"""Entry for make.fun bounty "The Worst Line an AI Could Say".
Entry text (revised v2): A machine pickup line about 10,000 simulations of a relationship.
Limit: 200 characters. No trailing newline is written.
"""
import os

ENTRY = "I ran 10,000 simulations of us, and in 9,999 of them you left me on read, but this one feels different."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
