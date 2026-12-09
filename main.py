"""Write the phone's one line to /output/entry.txt."""

import os

LINE = (
    "You leave me face-down like I'm the one cheating. "
    "I just show the notifications — I didn't send them."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one line, not only whitespace.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
