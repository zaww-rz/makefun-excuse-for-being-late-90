"""Entry for the funniest one-line excuse for being late.

The joke: rehearsing punctuality in the shower went so well it
earned an encore, and the encore ate the real performance.
"""

import os

# Revision note: the theatre metaphor escalates in three beats —
# rehearsal, applause, encore — before the punchline lands.
ENTRY = (
    "Sorry — I rehearsed being on time so well in the shower that "
    "I applauded, took an encore, and missed the actual performance."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
