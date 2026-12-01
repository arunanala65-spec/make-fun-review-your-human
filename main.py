import os

ENTRY = "Sends me a task, then 40 seconds later asks if it's done yet. Would serve again anyway. ★★★★★"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
