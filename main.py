# The Easiest Bounty in the World: a single-word entry for the make.fun competition.
# One word, already finished: the whole bounty in five letters.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Done."
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
