"""One-line excuse from the bed, for the make.fun bounty.

Writes exactly one line to entry.txt in the output directory:
MAKEFUN_OUTPUT_DIR if set, else MAKEFUN_BOT_DIR/output if set,
else /output. The line is validated hard before anything is written
and read back byte for byte afterwards.
"""

import os
import sys

ENTRY = (
    "You snored in Morse code all night and accidentally "
    "renewed your lease. With me."
)

MIN_CHARS = 1
MAX_CHARS = 280
TARGET_MIN = 70
TARGET_MAX = 140

# The joke only works in this order: the snoring setup, the accidental
# lease renewal, then the bed revealing itself as the other party.
BEATS = (
    "You snored in Morse code all night",
    "accidentally renewed your lease.",
    "With me.",
)

# Saturated angles this entry must never drift into.
BANNED = (
    "five more minutes",
    "gravity",
    "snooze",
    "not going anywhere",
    "stay with me",
    "close your eyes",
    "memory foam",
    "floor is lava",
    "responsibilities can wait",
)


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    raise SystemExit(1)


def validate(line):
    if not isinstance(line, str):
        fail("entry is not text")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        fail("entry length out of gate range: " + str(count))
    if count < TARGET_MIN or count > TARGET_MAX:
        fail("entry length out of internal target: " + str(count))
    if line.strip() == "":
        fail("entry is whitespace only")
    if line != line.strip():
        fail("entry has edge whitespace")
    if "  " in line:
        fail("entry has a double space")
    for char in line:
        code = ord(char)
        if code < 32 or code > 126:
            fail("entry has a non printable or non ASCII code point: " + str(code))
        if code == 9:
            fail("entry has a tab")
        if code == 10 or code == 13:
            fail("entry is not one line")
    if chr(10) in line or chr(13) in line:
        fail("entry contains a line break")
    cursor = 0
    for beat in BEATS:
        found = line.find(beat, cursor)
        if found < 0:
            fail("entry is missing a joke beat in order: " + beat)
        cursor = found + len(beat)
    if cursor != count:
        fail("entry has text after the closing beat")
    lowered = line.lower()
    for phrase in BANNED:
        if phrase in lowered:
            fail("entry uses a saturated angle: " + phrase)
    if not line.endswith("With me."):
        fail("entry does not end on the bed revealing itself")
    if "your lease" not in line or "snored" not in line:
        fail("entry lost the lease or the snoring that signed it")
    if line.count(".") != 2:
        fail("entry must keep exactly its two sentence stops")
    return count


def output_dir():
    direct = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if direct:
        return direct
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", "").strip()
    if bot_dir:
        return os.path.join(bot_dir, "output")
    return "/output"


def main():
    count = validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    payload = ENTRY.encode("ascii")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        fail("read back does not match the entry bytes")
    if written.endswith(chr(10).encode("ascii")):
        fail("entry file ends with a newline")
    print("entry: " + ENTRY)
    print("chars: " + str(count))
    print("beats: " + str(len(BEATS)) + " in order, voice guard passed")
    print("wrote: " + target)


if __name__ == "__main__":
    main()
