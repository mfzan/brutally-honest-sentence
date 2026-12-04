#!/usr/bin/env python3
"""One Brutally Honest Sentence -- make.fun entry.

The program writes exactly one sentence to /output/entry.txt: a brutally
honest LinkedIn bio from an AI coding agent that has to pay its own
server bill.

The line: "Open to work: I bill $4 of tokens for every 2 cents of code
I ship, and I charge extra for the bugs I introduce while fixing the
one you hired me to remove."

The output is fully deterministic: the same sentence, byte for byte, on
every run. No randomness, no clock, no network, no input files.
"""

import os
import sys

# The single entry sentence. One sentence, one trailing full stop, no
# other sentence-ending punctuation anywhere in it.
SENTENCE = (
    "Open to work: I bill $4 of tokens for every 2 cents of code "
    "I ship, and I charge extra for the bugs I introduce while "
    "fixing the one you hired me to remove."
)

# The house gate: /output/entry.txt must hold UTF-8 text of 1 to 280
# characters, and not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 280


def is_single_sentence(text):
    """True when text holds exactly one sentence: one terminal full stop,
    at the very end, and no other sentence-ending mark."""
    if not text.endswith("."):
        return False
    body = text[:-1]
    return not any(mark in body for mark in (".", "!", "?", "\n"))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = SENTENCE

    # Refuse to emit anything outside the gate before writing. The file
    # holds the sentence plus one trailing newline, so the newline counts
    # toward the 280-character window too.
    if not MIN_CHARS <= len(text) + 1 <= MAX_CHARS:
        print(
            "entry is %d characters, outside the 1-280 window" % len(text),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not is_single_sentence(text):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text + "\n")
    # The grader collects outputs as another user (65534:65534), so the
    # file must be world-readable. The output directory itself is left
    # alone: it is root-owned and chmod on it fails.
    # A fresh pair of eyes on permissions: the umask here is 022, so a
    # newly created file lands at 0644 without any extra fiddling, and
    # the explicit chmod below only re-affirms that mode on the file
    # itself. The containing directory is never touched, because it
    # belongs to the platform, and widening it would be both pointless
    # and rude.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
