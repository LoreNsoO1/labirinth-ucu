"""
pathfinder.py — Shortest path search algorithm module (Olia's branch).

Finds the shortest path from 'S' to 'E' in an n x m maze matrix.
Output contract:
    - List of coordinate tuples [(r, c), ...] representing the shortest path.
    - -1 if there is no exit / no valid path exists.

NOTE: Current implementation is a mock scaffold returning precomputed paths
for known mock mazes and -1 for unsolvable cases.
"""

from __future__ import annotations

from typing import TypeAlias

Grid: TypeAlias = list[list[str]]
Coord: TypeAlias = tuple[int, int]
PathResult: TypeAlias = list[Coord] | int

# Precomputed mock paths for the sample and generated mock mazes
_MOCK_PATHS: dict[tuple[int, int], list[Coord]] = {
    # 5x8 sample maze: S=(1, 1) -> E=(2, 5)
    (5, 8): [(1, 1), (2, 1), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (2, 5)],
    # 7x11 generated mock maze: S=(1, 1) -> E=(5, 9)
    (7, 11): [
        (1, 1), (2, 1), (3, 1), (4, 1), (5, 1),
        (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7),
        (4, 7), (3, 7), (3, 8), (3, 9), (4, 9), (5, 9),
    ],
}


def find_shortest_path(
    grid: Grid,
    start: Coord | None = None,
    end: Coord | None = None,
) -> PathResult:
    """
    [MOCK] Find the shortest path from start to end in the maze.

    Args:
        grid: 2D maze matrix containing '#', '.', 'S', 'E'.
        start: Optional (row, col) start coordinate.
        end: Optional (row, col) end coordinate.

    Returns:
        List of (row, col) tuples for the shortest path, or -1 if unreachable.

    TODO (Olia):
        - Implement Breadth-First Search (BFS) with O(n * m) time complexity.
        - Optionally compare with A* / Dijkstra for heuristics & weighted variants.
        - Handle edge cases: start == end, missing S/E, large grids (n, m < 10^4).
    """
    _ = (start, end)
    if not grid or not grid[0]:
        return -1

    shape = (len(grid), len(grid[0]))

    # Detect the unsolvable mock maze (where E is sealed off in row 3, col 5)
    if shape == (5, 8) and grid[2][4] == "#" and grid[2][5] == "#":
        return -1

    if shape in _MOCK_PATHS:
        return list(_MOCK_PATHS[shape])

    # Fallback mock response for unrecognized shapes until BFS is implemented
    return -1
