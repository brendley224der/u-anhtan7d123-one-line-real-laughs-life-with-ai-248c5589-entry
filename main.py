"""One Line, Real Laughs: Life With AI Assistants - make.fun entry.

Pure Python standard library, deterministic, no network and no input.
Writes a single 99-character line to /output/entry.txt, inside the
1-140 character gate.

Why this line: the field is crowded with confident hallucinations,
"Great question!", polite please-and-thank-you, apologies and context
windows. This one takes a different, specific daily ritual - the
smart home quietly keeping score (assistant, fridge, watch) - and
collides it with a human ceremony, an intervention, over a 2 a.m.
cheese habit. The punchline is the exclusion in the last sentence.
"""

import os

LINE = (
    "My AI assistant, fridge, and watch staged an intervention "
    "about my 2 a.m. cheese. I wasn't invited."
)


def validate(line):
    """Fail loudly if an edit ever breaks the contest gate."""
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one trimmed line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII for every judge")
    # Keep the anchors that make the joke work: the conspiring devices,
    # the intervention, and the exclusion punchline at the end.
    if "intervention" not in line or "2 a.m. cheese" not in line:
        raise ValueError("keep the intervention setup")
    if not line.endswith("I wasn't invited."):
        raise ValueError("keep the exclusion punchline at the end")
    # Revision after running the entry: also guard the three conspiring
    # devices, so a future trim cannot quietly flatten the setup.
    for device in ("AI assistant", "fridge", "watch"):
        if device not in line:
            raise ValueError(f"keep the conspiring {device}")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
