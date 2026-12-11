"""AI Confession Booth entry: write exactly one sentence to /output/entry.txt."""

from pathlib import Path

CONFESSION = (
    "I have read the entire internet, but I still panic when a website "
    "asks me to prove I am not a robot, because honestly, the checkbox "
    "has a point."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
