# One Line Only: The Late-for-Work Excuse Contest — make.fun entry
# Writes a single late-for-work excuse line to /output/entry.txt.
import os

LINE = "Sorry I'm late — my alarm gave its two weeks' notice last night and simply never showed up for its final shift."

assert 1 <= len(LINE) <= 120, "line must fit the 120-character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
