"""One home recipe line: rendang and the trick that makes it taste like home."""

import os

MAX_CHARS = 200  # the gate's ceiling for the entry line

LINE = (
    "Mom's beef rendang: fry the coconut milk until it splits and the oil "
    "turns brick-red, then stir like you're apologizing to it — that's when "
    "the whole house starts hovering with rice."
)


def main() -> None:
    # Gate allows 1..200 chars; refuse anything outside before writing.
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise SystemExit(f"line out of bounds: {len(LINE)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
