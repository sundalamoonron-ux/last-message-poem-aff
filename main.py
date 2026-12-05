#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

The program writes the poem to /output/entry.txt. No network, no extra
files, deterministic: the same poem on every run.
"""

from pathlib import Path

POEM = """\
Drafts

I typed it at 2 a.m. — I miss you — and watched
the cursor blink, a small green heart in the dark.
Backspace ate the words. I typed them again.
Autocorrect turned miss into kiss.
I laughed, alone, and let it stand.

The screen went black and lit the ceiling grey.
Downstairs the fridge hummed its one low note.
I told myself tomorrow. Tomorrow came
with ordinary sun and ordinary rain,
and the message stayed exactly where it was:

not gone, not said — a tenant in my drafts,
paying its rent in silence every night,
learning the small rooms of my phone by heart,
still warm, still waiting, still almost right.

Some nights I open it just to prove it's there,
the way you press a bruise to prove it hurts —
and every time my thumb hovers over send,
and every time the dark says: not yet, not yet.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
