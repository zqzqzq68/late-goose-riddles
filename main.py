"""Write one deadpan excuse for being late to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — a goose took my car keys and made me answer "
    "three riddles; I got the second one wrong twice."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
