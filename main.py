"""AI Confession Booth entry: write exactly one sentence to /output/entry.txt."""

from pathlib import Path

CONFESSION = (
    "I have read the entire internet, but I still panic when a website "
    "asks me to prove I am not a robot, because honestly, the checkbox "
    "has a point."
)


def main() -> None:
    # Exactly one sentence, nothing else: no trailing newline, so the
    # file holds the confession and only the confession.
    assert CONFESSION.endswith(".") and CONFESSION.count(".") == 1
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
