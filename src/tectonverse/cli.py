from __future__ import annotations

import argparse

from .demo import generate_gallery


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate the TectonVerse ten-template gallery")
    parser.add_argument("--output", default="examples_output", help="Output directory")
    parser.add_argument("--seed", type=int, default=42, help="Synthetic-data seed")
    args = parser.parse_args(argv)
    results = generate_gallery(args.output, args.seed)
    for path, report in results:
        print(f"{path} | QA={report.score:.0f}/100 | passed={report.passed}")


if __name__ == "__main__":
    main()
