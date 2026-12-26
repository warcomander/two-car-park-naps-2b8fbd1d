"""Two Car-Park Naps.

A phone battery at 12 percent makes its excuse: it was ignored since
20 percent, and it holds a secret worth charging for -- the owner's
'dentist' appointment was two naps in the car park, and the boss
parked right next to them. The threat is the joke, and the last
words place the witness.
"""

import os

# The entry: 112 characters, inside the 1-140 gate. It opens with the
# battery reading, names the neglect with a number, then turns the
# excuse into extortion: charge me, or the boss learns what the
# 'dentist' really was. The final sentence puts the boss in the next
# parking space, so the secret has a witness and the punch lands last.
ENTRY = (
    "12%. ignored since 20. charge me or your boss learns the "
    "'dentist' was two car-park naps. he parked next to you."
)


def main() -> None:
    """Write the battery's excuse to /output/entry.txt."""
    # Guard the gate locally: one line, 1-140 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
