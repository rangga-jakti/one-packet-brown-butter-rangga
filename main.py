import os

LINE = (
    "Brown the butter until it smells like toasted hazelnuts, "
    "then toss the drained noodles through it so every strand "
    "turns glossy, nutty, and restaurant-rich."
)


def main():
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
