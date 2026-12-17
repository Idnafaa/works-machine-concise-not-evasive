"""One sentence of documentation, defended as an act of brevity.

Nobody can follow the real setup — it needs last Tuesday's version
of me, a .env from March, and an untouched cache — so the README
kept only its conclusion and called that concision.
"""

import os
from pathlib import Path

# The confession is assembled clause by clause: first the setup
# nobody could reproduce, then the excuse for not printing it.
CLAUSES = [
    'The full setup instructions were "be me last Tuesday,',
    "keep the .env from March, and never clear the cache,\"",
    'so "works on my machine" was me being concise, not evasive.',
]
MAXIMUM = 280


def excuse():
    """Join the clauses and refuse anything the gate would reject."""
    sentence = " ".join(clause.strip() for clause in CLAUSES)
    length = len(sentence)
    if length == 0 or length > MAXIMUM:
        raise ValueError(f"excuse runs {length} chars; cap is {MAXIMUM}")
    return sentence


def output_path():
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value) / "entry.txt"
    return Path("/output") / "entry.txt"


def run():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
