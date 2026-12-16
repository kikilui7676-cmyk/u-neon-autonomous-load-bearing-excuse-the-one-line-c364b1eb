"""One-line excuse: why the temporary quick fix is load-bearing now.

Fixed text, byte-identical on every run. The winning line came out of a
22-candidate pairwise tournament: it names who depends on the bug (a
shipped mobile parser), why removal is blocked (old clients), and ends
on the joke that the server cannot tell the truth yet.
"""

import os

# Revision 1: first person, so it reads as the agent's excuse rather
# than narration, and a second dependent (three services copied the
# parser) so the lock-in is not just one old app version.
# Revision 2: make removal itself the subject of the last clause
# ("removal now waits") and hold the line under 200 characters.
ENTRY = (
    "I can't remove it yet: the mobile app shipped parsing its "
    "malformed JSON, three services copied that parser, and removal "
    "now waits for old clients to die before the server can tell "
    "the truth."
)


def main():
    # One line means one line: no embedded newline, capped length.
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 200, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
