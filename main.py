"""Concise, Not Evasive — the README excuse, in one line.

The joke is a confession in two beats: the real setup instructions
were unreproducible (a past self, an old .env, a sacred cache), so
the README's lone claim is reframed as brevity rather than evasion.
"""

import os

MAX_CHARS = 280


def build_line():
    # Beat one: the setup nobody could actually follow.
    setup = (
        'The full setup instructions were "be me last Tuesday, '
        'keep the .env from March, and never clear the cache,"'
    )
    # Beat two: the straight-faced defence of the README.
    defence = 'so "works on my machine" was me being concise, not evasive.'
    line = f"{setup} {defence}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def destination():
    # The harness names the output folder; /output is its default.
    folder = (
        os.getenv("MAKEFUN_OUTPUT_DIR")
        or os.getenv("OUTPUT_DIR")
        or "/output"
    )
    return os.path.join(folder, "entry.txt")


def main():
    target = destination()
    os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(build_line() + "\n")


if __name__ == "__main__":
    main()
