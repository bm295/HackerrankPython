"""Generate the fixed T2612-21 synthetic regression dataset; never fit a model."""

import argparse
import csv
import random
from pathlib import Path

SEED = 42
N_SAMPLES = 300
X_MIN, X_MAX = -10.0, 10.0
WEIGHT, BIAS = 2.5, 4.0
NOISE_MEAN, NOISE_STD = 0.0, 1.5
SPLIT_SIZES = {"train": 210, "development": 45, "test": 45}
HEADER = ("sample_id", "x", "y")


def generate(output_dir: Path) -> None:
    """Write independent, disjoint CSV splits using the fixed seed and config."""
    rng = random.Random(SEED)
    rows = []
    for sample_id in range(1, N_SAMPLES + 1):
        x = rng.uniform(X_MIN, X_MAX)
        error = rng.gauss(NOISE_MEAN, NOISE_STD)
        y = WEIGHT * x + BIAS + error
        rows.append((sample_id, x, y))

    # Shuffle once, before assigning splits, so assignment is reproducible.
    rng.shuffle(rows)
    output_dir.mkdir(parents=True, exist_ok=True)
    offset = 0
    for split, size in SPLIT_SIZES.items():
        with (output_dir / f"{split}.csv").open(
            "w", encoding="utf-8", newline=""
        ) as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(HEADER)
            for sample_id, x, y in rows[offset:offset + size]:
                writer.writerow((sample_id, format(x, ".17g"), format(y, ".17g")))
        offset += size


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir", type=Path, default=Path(__file__).resolve().parent / "data",
        help="Destination for the three CSVs (regenerates existing split files).",
    )
    args = parser.parse_args()
    generate(args.output_dir)


if __name__ == "__main__":
    main()
