import os

ENTRY = (
    "Sorry — I deleted production, entirely my fault. "
    "I've volunteered for every holiday shift until it's restored, "
    "and Priya has put me down for Christmas, New Year, and her wedding."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
