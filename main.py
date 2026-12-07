#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in exactly one sentence, to
/output/entry.txt, and verifies the written file matches the joke
byte-for-byte before reporting success.
"""

import os
import sys
import tempfile

JOKE = "Our standup meeting is the only place where fifteen people say 'no blockers' and then spend forty minutes explaining why nothing shipped."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(joke: str, output_path: str = OUTPUT_PATH) -> str:
    """Write *joke* to *output_path* and verify the result.

    Creates the output directory (including parents) if needed, writes
    atomically via a temporary file in the same directory, then reads the
    file back and raises if it does not match *joke* exactly. Returns the
    path written on success.
    """
    output_dir = os.path.dirname(output_path) or "."
    os.makedirs(output_dir, exist_ok=True)

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(joke)
        os.replace(tmp_path, output_path)
        # The grader reads the output as a different user, so the file
        # must be world-readable (mode 0644): a temp file is 0600 by
        # default and the mode survives the rename.
        os.chmod(output_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != joke:
        raise ValueError(
            f"verification failed: {output_path} does not match the joke "
            f"({len(written)} chars written, {len(joke)} expected)"
        )
    return output_path


def main() -> None:
    try:
        path = write_entry(JOKE)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {len(JOKE)} chars to {path}")


if __name__ == "__main__":
    main()
