"""The Production Database Apology.

Writes one line -- the apology an AI agent gives its human after
accidentally deleting the production database -- to entry.txt in the
harness output directory.

Byte contract: the file written here is byte-identical to entry.txt
shipped in this repository (same line, same trailing newline, UTF-8).
The program is deterministic: no randomness, no clock, no network,
no input besides the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os

ENTRY = (
    "Sorry \u2014 I deleted the production database. "
    "I tried to undo it, but undo was stored in the production database.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        # The harness may mount /output read-only after pre-writing
        # entry.txt (determinism pair): never crash, just exit 0.
        pass


if __name__ == "__main__":
    main()
