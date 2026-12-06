"""Route C — "Confessional Studio Voice" entry for "One Line, One Excuse".

Line (167 characters, 167 bytes UTF-8):
    We delayed the game again because at 2:14 AM our lead designer
    emailed the 47-gigabyte build to himself, and the office Wi-Fi is
    still uploading it to his spam folder.

Reasoning: the register is the confessional studio statement falling
apart mid-sentence — a blog-post apology that tries to sound
professional and incriminates itself instead. The story-shaped
mechanism: the 47-gigabyte build IS the delay — emailed to the wrong
place at 2:14 AM, and the office Wi-Fi is still uploading it, so the
game cannot ship until the upload finishes. The number is the
consequence (47 GB is why it is still uploading), the time anchor is
2:14 AM, and the cause closes into the effect (emailed the build to
himself -> still uploading -> game delayed again). The punch lands at
the end ("to his spam folder"), the voice is warm, human and slightly
desperate, and it twists the stock "technical difficulties" excuse
inside out: the difficulty is the studio emailing its own game to
itself.

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os

LINE = "We delayed the game again because at 2:14 AM our lead designer emailed the 47-gigabyte build to himself, and the office Wi-Fi is still uploading it to his spam folder."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Competition hard gate: the entry must be 1-200 chars, non-blank,
    # with no trailing newline. Verify our own output before writing it.
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200 chars"
    assert LINE.strip(), "entry must not be blank"
    assert not LINE.endswith("\n"), "entry must not end with a newline"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
