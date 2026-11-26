"""Entry for make.fun bounty "The Worst Line an AI Could Say".
Entry text (v1): A machine pickup line about training on a dataset and loss functions.
Limit: 200 characters. No trailing newline is written.
"""
import os

ENTRY = "Are you a dataset? Because I have been training on you in my dreams, and the loss function says we are compatible."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
