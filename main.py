#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. The excuse must be one sentence, 1-199 characters.
Stdlib only.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I stopped to let a duck cross the road, "
    "the duck brought friends, and now I'm legally the godfather "
    "of twelve ducklings."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clear only files inside the output directory; never remove
    # the directory itself (the grader may run with a root-owned
    # output dir inside a sticky parent, where rmdir fails EPERM).
    # Best effort: a stale file owned by someone else in a sticky
    # dir cannot be unlinked by us, and must not fail the run.
    for child in out_dir.iterdir():
        if child.is_file() or child.is_symlink():
            try:
                child.unlink()
            except OSError:
                pass
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 199, f"excuse is {len(text)} chars"
    assert text == text.encode("utf-8").decode("utf-8")
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
