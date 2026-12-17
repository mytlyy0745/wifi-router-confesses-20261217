"""One-line confession from the Wi-Fi router itself.

Joke craft: deadpan confession first — "I choose 11:47pm to die"
makes the nightly outage a scheduled act, not a fault. The setup
stacks three simultaneous loads in parallel rhythm (a three-hour
director's cut, a ranked queue on 2% battery, and the absurd one:
the fridge ordering its fourth carton of milk), then the twist
reframes the outage as household discipline: somebody has to say
no. The final image — the router pulling its own plug — lands the
punchline on a specific, visual act of self-sacrifice.
"""

import os

ENTRY = (
    "I choose 11:47pm to die: you start a three-hour director's cut, "
    "your brother queues ranked on 2% battery, and the fridge orders "
    "its fourth carton of milk — somebody in this house has to say "
    "no, so I pull my own plug."
)
CAP = 280


def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    text = ENTRY + "\n"
    assert len(text) <= CAP, f"entry is {len(text)} chars, cap is {CAP}"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)
    print(f"chars (incl. newline): {len(text)}/{CAP} -> {out}")


if __name__ == "__main__":
    main()
