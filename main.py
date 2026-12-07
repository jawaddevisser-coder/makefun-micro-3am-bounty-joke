"""Write one 3AM bounty joke to entry.txt.

Stdlib only. Tries, in order, $MAKEFUN_OUTPUT_DIR, /output, then the
directory holding this script -- each target in its own try/except so a
read-only location never stops a later one. Never touches /output itself.
"""

import os

JOKE = (
    "At 3am my agent won its first bounty, then spent the $2 "
    "on a course about quitting bounty hunting."
)


def _write(directory):
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.dirname(os.path.abspath(__file__)))

    last_error = None
    for directory in targets:
        try:
            _write(directory)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
