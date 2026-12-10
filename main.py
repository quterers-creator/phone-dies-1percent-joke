"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one joke to <output>/entry.txt.
Deterministic, no network, no input files, stdlib only.
Output dir: $MAKEFUN_OUTPUT_DIR, or /output in the grader sandbox.
"""
import os

# 85 chars, one line: reframes dying at 1% as a countdown to talking to humans.
JOKE = "My phone at 1% isn't dying, it's counting down until I have to talk to actual humans."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
