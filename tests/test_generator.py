import unittest

from slitherlink_game.generator import SlitherlinkPuzzle


class TestSlitherlinkGenerator(unittest.TestCase):
    def test_generate_puzzle(self):
        puzzle = SlitherlinkPuzzle.create(
            rows=5,
            cols=5,
            clue_fraction=0.5,
            min_loop_length=12,
            seed=42,
            timeout=10,
        )

        self.assertEqual(puzzle.rows, 5)
        self.assertEqual(puzzle.cols, 5)
        self.assertTrue(len(puzzle.path) >= 13)
        self.assertEqual(
            len(puzzle.clues),
            max(1, int(len(puzzle.square_counts) * 0.5)),
        )
        self.assertTrue(all(0 <= x < 4 and 0 <= y < 4 for x, y in puzzle.clues))
        self.assertEqual(len(puzzle.edges), len(puzzle.path) - 1)


if __name__ == "__main__":
    unittest.main()
