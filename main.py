"""One line, three ingredients, one small trick.

The dish is pan-crisped potato gnocchi: the gnocchi fry untouched in
butter until their undersides turn properly golden, the butter browns
around them, and shaved parmesan lands at the end. Browning the butter
and resisting the urge to stir is the whole fine-dining trick — nutty,
glossy, and crisp-edged from three cheap things.
"""

import os

LINE = (
    "Pan-crisped potato gnocchi in browned butter with shaved parmesan: "
    "leave it untouched till golden, then toss off heat for a nutty, "
    "restaurant gloss."
)

MAX_CHARS = 160


def check_line(line: str) -> str:
    """Guard the gate rules: one line, non-empty, within the cap."""
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be blank"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    return line


def write_entry(line: str) -> str:
    """Write the line where the judge reads it, /output/entry.txt."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def crisp_notes() -> list[str]:
    """The three beats that make three ingredients taste expensive.

    1. Dry pan first, butter second — wet gnocchi steam instead of crisp.
    2. Hands off: the golden crust only forms if nothing moves for
       three full minutes; peeking early tears it.
    3. Parmesan off heat, so it melts into the browned butter as a
       gloss instead of clumping into strings on the hot pan.
    """
    return [
        "dry pan, then butter",
        "three untouched minutes for the crust",
        "parmesan off heat for gloss, not clumps",
    ]


def main() -> None:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    print("trick:", "; ".join(crisp_notes()))


if __name__ == "__main__":
    main()
