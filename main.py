import os

# The whole entry is this one line: dish, trick, and Grandma's verdict.
LINE = (
    "Grandma's scallion pancakes laminate with hot lard, fry till they "
    "blister and tear in flaky layers; she slaps your hand, then gives "
    "you the torn one."
)


def main():
    out = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
