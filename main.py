import os

# The CAPTCHA line: the machine's voice, suspicious and smug.
# Select all squares is the familiar command.
# No, not those is the arbitrary power move.
# Negotiating with a grid is the human humiliation.
# Permission to log in is what is really being sold.
# One line, under the 200 character gate.

LINE = (
    "Select all squares with traffic lights. No, not those. I just enjoy "
    "watching a grown adult negotiate with a grid for permission to log in."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
