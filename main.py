"""Explain a modern job to grandma in one line.

Writes a single original sentence (at most 25 words) to
/output/entry.txt. Deterministic: no clock, no randomness,
no network, no model calls.

The job is software engineer, translated into grandma's
kitchen: code is a recipe, the computer is a robot cook,
and a bug is a typo the cook obeys anyway. The laugh lands
on the last image -- the soup catching fire -- while the
job stays recognisable from the first five words.
"""

from pathlib import Path

GREETING = "Grandma,"
JOB = "I'm a software engineer:"
SETUP = "I write recipes for a robot cook"
TWIST = "who follows them exactly,"
PUNCH = "including the typo that sets the soup on fire."


def build_line() -> str:
    """Assemble the one sentence from its parts.

    Plain words only, no industry jargon: recipe, robot cook,
    typo, soup. Every grandma knows a recipe followed too
    literally, so the job clicks before the punchline, and
    the burning soup gives her the laugh on one read.
    """
    return f"{GREETING} {JOB} {SETUP} {TWIST} {PUNCH}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, must be 1-200")
    if len(line.split()) > 25:
        raise ValueError(f"line is {len(line.split())} words, must be <= 25")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    # Write exactly the sentence: no trailing newline, so the
    # file holds one line of 1-200 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
