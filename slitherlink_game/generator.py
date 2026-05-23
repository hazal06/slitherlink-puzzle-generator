from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple

from .utils import run_with_timeout

Point = Tuple[int, int]
Edge = Tuple[Point, Point]
CellCoord = Tuple[int, int]

@dataclass(frozen=True)
class SlitherlinkPuzzle:
    rows: int
    cols: int
    spacing: int
    points: List[Point]
    path: List[Point]
    edges: Set[Edge]
    square_counts: Dict[CellCoord, int]
    clues: Dict[CellCoord, int]

    @classmethod
    def create(
        cls,
        rows: int = 8,
        cols: int = 8,
        spacing: int = 1,
        clue_fraction: float = 0.4,
        min_loop_length: int = 30,
        seed: Optional[int] = None,
        timeout: int = 15,
    ) -> "SlitherlinkPuzzle":
        if seed is not None:
            random.seed(seed)

        points, path, square_counts = run_with_timeout(
            generate_loop,
            args=(rows, cols, spacing, min_loop_length),
            timeout=timeout,
        )

        edges = {tuple(sorted(edge)) for edge in zip(path, path[1:])}
        clues = hide_clues(square_counts, clue_fraction)

        return cls(
            rows=rows,
            cols=cols,
            spacing=spacing,
            points=sorted(points),
            path=path,
            edges=edges,
            square_counts=square_counts,
            clues=clues,
        )


def hide_clues(square_counts: Dict[CellCoord, int], clue_fraction: float = 0.4) -> Dict[CellCoord, int]:
    if not 0.0 <= clue_fraction <= 1.0:
        raise ValueError("clue_fraction must be between 0.0 and 1.0")

    count = max(1, int(len(square_counts) * clue_fraction))
    selected = random.sample(list(square_counts.items()), count)
    return dict(selected)


def generate_loop(rows: int, cols: int, spacing: int = 1, min_loop_length: int = 30):
    x = [i * spacing for i in range(cols)]
    y = [i * spacing for i in range(rows)]
    points = set((xi, yi) for yi in y for xi in x)

    def neighbors(point: Point) -> List[Point]:
        px, py = point
        deltas = [(spacing, 0), (-spacing, 0), (0, spacing), (0, -spacing)]
        return [
            (px + dx, py + dy)
            for dx, dy in deltas
            if (px + dx, py + dy) in points
        ]

    def dfs(path: List[Point], visited: Set[Point]) -> Optional[List[Point]]:
        current = path[-1]
        for candidate in random.sample(neighbors(current), len(neighbors(current))):
            if candidate == path[0] and len(path) >= min_loop_length:
                return path + [path[0]]

            if candidate not in visited:
                visited.add(candidate)
                result = dfs(path + [candidate], visited)
                if result:
                    return result
                visited.remove(candidate)
        return None

    for attempt in range(20):
        start = random.choice(list(points))
        path = dfs([start], {start})
        if path is not None:
            edges = {tuple(sorted(edge)) for edge in zip(path, path[1:])}
            square_counts = {}

            for cx in range(cols - 1):
                for cy in range(rows - 1):
                    p1 = (cx * spacing, cy * spacing)
                    p2 = ((cx + 1) * spacing, cy * spacing)
                    p3 = ((cx + 1) * spacing, (cy + 1) * spacing)
                    p4 = (cx * spacing, (cy + 1) * spacing)
                    sides = [(p1, p2), (p2, p3), (p3, p4), (p4, p1)]
                    count = sum(tuple(sorted(side)) in edges for side in sides)
                    square_counts[(cx, cy)] = count

            return points, path, square_counts

    raise RuntimeError("Failed to generate a valid Slitherlink loop")
