"""Emit the entry: one line, the funniest thing a dying laptop would say.

The judge reads the single line below verbatim, so this program writes that
text and nothing else. MAKEFUN_OUTPUT_DIR keeps it runnable here while the
grader hands in its own /output mount.
"""
import os

LINE = (
    "Battery at 1%: I spent my last electron installing an update "
    "instead of saving your work. Priorities."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
