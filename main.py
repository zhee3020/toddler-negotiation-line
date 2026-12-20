import os

ENTRY = "One more story, no broccoli, and I will go to bed like a tiny CEO who just won the merger."


def validate(text):
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text, "entry must be one line"
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
