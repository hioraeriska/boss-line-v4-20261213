import os
from pathlib import Path

LINE = (
    "Congrats on my idea in the all-hands \u2014 next time steal slide 14 "
    "too, so you can answer the second question: what it costs."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    print(LINE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
