"""AgentQuest growth-sentence entry."""

import os

ENTRY = (
    "Mint a streak badge only after 7 consecutive daily check-ins, then let "
    "it visibly fade each missed day so holders return daily to restore its "
    "glow."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
