"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact price call plus one sentence of concrete reasoning to
/output/entry.txt. Python stdlib only, no network, deterministic.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $43,361 on 7 December. "
    "Sellers exhaust after the $40,703 capitulation wick and dip "
    "buyers step in to reclaim the 5 December close."
)


def resolve_output_path():
    """Resolve the output path: ENTRY_OUTPUT, then OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR, else /output/entry.txt."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 240):
        raise SystemExit("entry text must be 1-240 characters")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    # Read-back guard: the bytes on disk must be exactly the entry text.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY_TEXT")


if __name__ == "__main__":
    main()
