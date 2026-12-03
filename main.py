import os
import sys


def main():
    line = "Two stars: adulthood is a monthly subscription whose only feature is worrying about things I can't fix."
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 160 characters, not only whitespace,
    # and the task caps the line at 25 words.
    if not line.strip():
        sys.exit("entry is blank")
    if len(line) > 160:
        sys.exit("entry is %d characters, over the 160 limit" % len(line))
    if len(line.split()) > 25:
        sys.exit("entry is %d words, over the 25-word limit" % len(line.split()))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
