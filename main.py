import os

LINE = (
    "Family update, 2 AM: he's opened me four times, eaten nothing, "
    "and is reading the mustard label like it owes him money."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
