# A phone at 3% battery says its last words.
# It guards the photo gallery to the very end.
import os

LINE = "Dying at 3% in a rideshare with 2% of your dignity: no, I will not show the driver your photo gallery."
LIMIT = 140

def main() -> None:
    if "\n" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
