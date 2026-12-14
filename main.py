import os

LINE = (
    "Your Friday 6:04pm 'quick question' cost me a weekend and 47 slides, "
    "so your Monday 9:02 'no rush, let's park it' was a masterclass in leadership."
)


def main():
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
