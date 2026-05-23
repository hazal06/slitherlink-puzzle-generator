import argparse
import sys

from .generator import SlitherlinkPuzzle
from .renderer import plot_puzzle, plot_solution


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python slitherlink.py",
        description="Generate and visualize Slitherlink puzzles.",
    )
    parser.add_argument("--rows", type=int, default=8, help="Number of grid rows")
    parser.add_argument("--cols", type=int, default=8, help="Number of grid columns")
    parser.add_argument(
        "--clues",
        type=float,
        default=0.4,
        help="Fraction of cells that show a clue (0.0 to 1.0)",
    )
    parser.add_argument(
        "--min-length",
        type=int,
        default=30,
        help="Minimum loop length when generating a puzzle",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=15,
        help="Seconds to wait before retrying loop generation",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for reproducible puzzles",
    )
    parser.add_argument(
        "--solution",
        action="store_true",
        help="Display the solved loop after rendering the puzzle",
    )
    parser.add_argument(
        "--save",
        type=str,
        default=None,
        help="Optional file path to save the puzzle image",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        puzzle = SlitherlinkPuzzle.create(
            rows=args.rows,
            cols=args.cols,
            spacing=1,
            clue_fraction=args.clues,
            min_loop_length=args.min_length,
            seed=args.seed,
            timeout=args.timeout,
        )
    except Exception as error:
        print(f"Error generating puzzle: {error}")
        sys.exit(1)

    print("Slitherlink puzzle generated")
    print(f"Board size: {args.rows}x{args.cols}")
    print(f"Clues shown: {len(puzzle.clues)} of {len(puzzle.square_counts)}")

    plot_puzzle(puzzle, save_path=args.save)

    if args.solution:
        plot_solution(puzzle)
        return

    answer = input("Type 'solution' to show the solved loop, or press Enter to exit: ").strip().lower()
    if answer == "solution":
        plot_solution(puzzle)
