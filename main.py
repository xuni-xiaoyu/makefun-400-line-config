"""Funniest One-Line Excuse: a 400-line config for Hello World.

The excuse confesses the real sin of over-engineering: the
config exists so the greeting can serve everyone, and the
punchline is that it now serves no one until configured.
"""

from pathlib import Path

SETUP = "I added 400 lines of config so Hello World could be all things to all people;"
PUNCHLINE = "it now greets nobody until someone configures the greeting."
LIMIT = 300


def compose() -> str:
    """Join the confession and the consequence into one line."""
    return f"{SETUP} {PUNCHLINE}"


def checked(line: str) -> str:
    """Enforce the gate: one line, non-empty, within the cap."""
    if "\n" in line or line != line.strip():
        raise ValueError("the excuse must stay on one clean line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, limit {LIMIT}")
    return line


def main() -> None:
    line = checked(compose())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"{line} [{len(line)}/{LIMIT}]")


if __name__ == "__main__":
    main()
