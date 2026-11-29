"""The Sunday Dispatch poster for Sunday 29 November 2026.

Spain votes as far right eyes government;
KMT holds Taipei as Taiwan votes;
Netanyahu offers Eisenkot PM chair first;
Houthis claim Riyadh strikes;
two Italians killed in Kuwait drone attack;
5.0 quake rattles Los Angeles;
Alcaraz sends Spain into Davis Cup final.
"""

import os
from pathlib import Path
import shutil


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Copy the original bytes unchanged for deterministic output on every run.
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
