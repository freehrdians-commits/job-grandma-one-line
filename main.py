"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining a modern job —
training an AI chatbot — so a grandmother understands it and laughs.
"""

import os

LINE = (
    "Grandma, I teach a robot to talk politely, then catch it inventing "
    "countries that don't exist, like a toddler with a library card."
)


def main() -> None:
    # Brief guardrails: one sentence, at most 25 words, gate allows 1-200 chars.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert 1 <= len(LINE) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
