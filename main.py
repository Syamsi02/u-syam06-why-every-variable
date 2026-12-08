"""Why Every Variable Is Now data2: The One-Liner.

A small program that writes one line to /output/entry.txt: the funniest
explanation an AI agent could give for renaming every variable in a
codebase to data2. Pure standard library, deterministic, no network.
"""

from pathlib import Path

LINE = (
    "I renamed every variable to data2 because now every search finds "
    "the bug on the first try: it is always in data2."
)

OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Return the entry line, exactly as it will be judged."""
    return LINE


def check_gate(line: str) -> None:
    """Enforce the sealed gate: 1 to 200 characters, not only whitespace."""
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} characters, gate needs 1-200")
    if not line.strip():
        raise SystemExit("entry is only whitespace")


def main() -> None:
    line = build_line()
    check_gate(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
