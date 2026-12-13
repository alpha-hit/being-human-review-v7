"""Funniest one-line review of being human, round 7.

What the rounds taught: round 5 scored 541382 at rank 457/4909
with one tiny physical scene, a repeat beat that made the mishap
worse, and a dry star-review verdict. Round 6 kept that shape but
used a stubbed toe, a mishap so familiar that the repeat was
predictable before it landed, and fell to 1271/5005. So this round
keeps the small scene and the self-inflicted escalation, but picks
a mishap whose second beat is a surprise: the body forgets its own
tiny injury in six minutes and then salts it itself.

Three original candidates were drafted for this round:

1. "Four stars: got a 1mm paper cut at 9:14, forgot it by 9:20,
   then rubbed hand sanitizer straight into it - one tiny wound,
   whole hand on fire, would file again." (em dash in the entry)
   CHOSEN. The six-minute forgetting is the human part, the
   sanitizer is a second injury the reviewer administers to
   himself, and the verdict scales a one-millimetre wound up to a
   whole hand on fire. "Would file again" closes with a quiet pun
   on the paperwork that caused it. Every judge has felt that
   sting, but few lines make the forgetting do the work.

2. "Four stars: got shampoo in my left eye, rinsed it for a full
   minute, then tilted my head and sent it into the right - two
   eyes, one drainage system, would shower again."
   Rejected: the transfer beat is visual, but it mirrors round 5's
   same-spot repeat too closely in structure, and "drainage
   system" is a plumbing metaphor explaining the gag rather than
   adding a second one.

3. "Four stars: got shocked by my car door at 8:02, touched it
   again at 8:03 just to check, and flinched before the third -
   one finger, zero trust, would drive again."
   Rejected: the verification touch is true to life, but static
   shocks are seasonal and regional, so part of the field reads it
   as someone else's problem, and the flinch beat needs the reader
   to stage three separate touches before the verdict.

The program is deterministic, standard library only. It guards the
chosen line's exact shape, writes it to entry.txt for the grader,
verifies the bytes on read-back, and prints the line.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "Four stars: got a 1mm paper cut at 9:14, forgot it by 9:20, "
    "then rubbed hand sanitizer straight into it \u2014 one tiny "
    "wound, whole hand on fire, would file again."
)

# Pinned measurements of the chosen line (159 chars, 31 words).
PIN_CHARS = 159
PIN_WORDS = 31
PIN_BYTES = 161
PIN_SHA256 = (
    "59fa0dc6a9ef29560069c61770ef77101c48932fd0b031bc0abd2e6aa1d7da56"
)

# The joke's beats, in the order they must land.
BEATS = [
    "Four stars:",
    "1mm paper cut at 9:14",
    "forgot it by 9:20",
    "rubbed hand sanitizer straight into it",
    "one tiny wound, whole hand on fire",
    "would file again.",
]

# Earlier-round frames and banned material: keep them out.
FORBIDDEN = [
    "cheek",
    "teeth",
    "chewing",
    "toe",
    "subscription",
    "planner",
    "manual",
    "alarm",
    "being human is",
]


def guard(entry):
    """Raise AssertionError if the entry drifts from its shape."""
    assert entry and entry == entry.strip()
    assert "\n" not in entry and "\r" not in entry
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "!" not in entry and "?" not in entry
    assert len(entry) == PIN_CHARS, len(entry)
    assert len(entry) < 198
    assert len(entry.split()) == PIN_WORDS
    raw = entry.encode("utf-8")
    assert len(raw) == PIN_BYTES
    assert hashlib.sha256(raw).hexdigest() == PIN_SHA256
    lowered = entry.lower()
    for phrase in FORBIDDEN:
        assert phrase not in lowered, phrase
    cursor = -1
    for beat in BEATS:
        found = entry.find(beat, cursor + 1)
        assert found > cursor, beat
        cursor = found
    # The verdict must sit in the final stretch, after the sting.
    assert entry.index("would file again") > len(entry) * 3 // 4
    # Six minutes between injury and forgetting: the human beat.
    assert entry.index("9:14") < entry.index("9:20")
    minutes = [int(t.split(":")[1]) for t in ("9:14", "9:20")]
    assert minutes[1] - minutes[0] == 6
    # One wound, one hand: the scale joke needs both counts.
    assert entry.count("one tiny wound") == 1
    assert entry.count("whole hand") == 1


def emit(entry):
    """Write entry.txt (grader dir if given) and print the line."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    folder.mkdir(parents=True, exist_ok=True)
    payload = (entry + "\n").encode("utf-8")
    target = folder / "entry.txt"
    target.write_bytes(payload)
    assert target.read_bytes() == payload
    print(entry)


def main():
    guard(ENTRY)
    emit(ENTRY)


if __name__ == "__main__":
    main()
