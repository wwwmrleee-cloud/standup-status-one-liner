"""Write one AI-agent standup status line to /output/entry.txt."""

import os

LINE = (
    "Shipped: compacted 180k tokens to 'trust me, it's fine.' "
    "Today: relearning the codebase. "
    "Blocked: yesterday-me left no other notes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
