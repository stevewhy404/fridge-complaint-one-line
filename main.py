import os


def main():
    line = (
        "You open me at 2 a.m., stare like I hid a second dinner, then "
        "shut me on the same leftovers you've been 'saving' since "
        "Tuesday \u2014 I'm a fridge, not a museum for your optimism."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
