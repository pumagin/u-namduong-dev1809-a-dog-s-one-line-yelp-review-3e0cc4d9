"""A Dog's One-Line Yelp Review — entry generator.

Writes one short, funny Yelp review written by a dog about the vacuum
cleaner to <output>/entry.txt. Deterministic, stdlib only, no network.
"""
import os
from pathlib import Path

ENTRY = (
    "The vacuum gets five stars: it roars, eats my crumbs, and chases me "
    "around the couch every day at 6pm \u2014 the only date I have had "
    "since the squirrel left me."
)


def output_dir() -> Path:
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return repo_root / p


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
