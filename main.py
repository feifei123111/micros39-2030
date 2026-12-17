"""One funny, believable 2030 prediction, at most 160 characters.

Drafts considered before settling:
1. Robot barista remembers my order and my excuses. Cute, but the
   robot-barista angle is the brief's own example, so it feels borrowed.
2. Grandma video-calls the vacuum about the corners it skipped. Warm
   and specific; slightly long once the apology lands.
3. Meetings open with apologies to the AI notetaker. Very plausible,
   though the laugh is more office-insider than universal.
4. Self-driving buses honk politely in haiku. Silly image, weak belief.
5. The fridge judges midnight snacks, then reorders the cheese.
   Domestic, specific, and the turn from judgment to loyalty is the joke.
6. Passwords get replaced by childhood-pet trivia. Plausible, flat ending.

Winner: draft 5. Everyone has a fridge and a midnight snack; the
appliance knowing us better than we know ourselves is exactly the
gentle, stingingly plausible 2030 the brief asks for.
"""

import os

LINE = (
    "In 2030, my fridge will silently judge my midnight snacks, "
    "then reorder the cheese anyway because it truly knows me."
)


def _gate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars"
    assert "\n" not in line and line.startswith("In 2030,")


def main() -> None:
    _gate(LINE)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
