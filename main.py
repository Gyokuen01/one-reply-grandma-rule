"""Write the one reply that ends a heated group chat.

The mechanism is self-enforcing: replying again is no longer free.
Whoever breaks the silence inherits the worst job in the thread,
explaining the whole fight to Grandma, out loud, from the start,
performing every participant. Nobody wants that job, so the
argument stops cold without anyone having to lose it.
"""

import os

MESSAGE = (
    "Whoever types next must explain this entire argument to Grandma, "
    "out loud, from the beginning, doing everyone's voices."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the message deterministically to the gate's output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
