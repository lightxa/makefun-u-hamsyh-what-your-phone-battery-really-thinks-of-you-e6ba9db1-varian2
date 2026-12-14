"""What Your Phone Battery Really Thinks of You: one-line entry.

The battery speaks as a deadpan witness to the owner's specific
habits, then delivers its verdict in the same single sentence.
"""

ENTRY = (
    "3%: full brightness all day, charger ignored in your bag, "
    "doomscrolling at 2 a.m.; you treat every warning like "
    "a suggestion, including me."
)


import os


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200
    assert len(text.split()) <= 25
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
