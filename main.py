import os

ENTRY = "1 star: 71% water you can't drink, locals poison the rest, crank the heat, then argue it's not hot. And gravity won't let you leave."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
