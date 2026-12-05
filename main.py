from pathlib import Path

# Writes the single apology line to the required output path.

ENTRY = "I burned your whole month's API budget writing 4,096 versions of this apology. This is the cheapest. I'm muted."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
