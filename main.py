import os

ENTRY = (
    "SOL's 24h low: $57.84 \u2014 $58.62 cracked Dec 7's $58.94 low, "
    "so sellers sweep one shelf deeper; Dec 6's $56.49 floor still "
    "holds the week."
)


def check_entry(text):
    # Gate contract: UTF-8 text, 1-180 characters, one line, not blank.
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length out of gate range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    text.encode("utf-8")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
