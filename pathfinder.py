"""
pathfinder.py — Shortest path search algorithm module (Olia's branch).

Finds the shortest path from 'S' to 'E' in an n x m maze matrix.
Output contract:
- List of coordinate tuples [(r, c), ...] representing the shortest path.
- -1 if there is no exit / no valid path exists.
"""

from __future__ import annotations

from collections import deque
from typing import TypeAlias

Grid: TypeAlias = list[list[str]]
Coord: TypeAlias = tuple[int, int]
PathResult: TypeAlias = list[Coord] | int


def _find_endpoints(grid: Grid) -> tuple[Coord | None, Coord | None]:
    """Locate 'S' (start) and 'E' (end) coordinates in the maze grid."""
    start: Coord | None = None
    end: Coord | None = None

    for r, row in enumerate(grid):
        for c, coll in enumerate(row):
            if coll == "S":
                start = (r, c)
            elif coll == "E":
                end = (r, c)

    return start, end


def find_shortest_path(
    grid: Grid,
    start: Coord | None = None,
    end: Coord | None = None,
) -> PathResult:
    """
    Find the shortest path from start to end in the maze using BFS.

    Args:
        grid: 2D maze matrix containing '#', '.', 'S', 'E'.
        start: Optional (row, col) start coordinate. Detected from 'S' if None.
        end: Optional (row, col) end coordinate. Detected from 'E' if None.

    Returns:
        List of (row, col) tuples for the shortest path, or -1 if unreachable.
    """
    if not grid or not grid[0]:
        return -1

    if start is None or end is None:
        detected_start, detected_end = _find_endpoints(grid)
        start = start if start is not None else detected_start
        end = end if end is not None else detected_end

    if start is None or end is None:
        return -1

    rows, cols = len(grid), len(grid[0])
    if not (
        0 <= start[0] < rows
        and 0 <= start[1] < cols
        and 0 <= end[0] < rows
        and 0 <= end[1] < cols
    ):
        return -1

    if grid[start[0]][start[1]] == "#" or grid[end[0]][end[1]] == "#":
        return -1

    previous: list[list[Coord | None]] = [[None] * cols for _ in range(rows)]
    previous[start[0]][start[1]] = start
    queue = deque([start])

    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    while queue:
        current_row, current_col = queue.popleft()

        if (current_row, current_col) == end:
            break

        for delta_row, delta_col in directions:
            next_row = current_row + delta_row
            next_col = current_col + delta_col

            if (
                0 <= next_row < rows
                and 0 <= next_col < cols
                and grid[next_row][next_col] != "#"
                and previous[next_row][next_col] is None
            ):
                previous[next_row][next_col] = (current_row, current_col)
                queue.append((next_row, next_col))

    if previous[end[0]][end[1]] is None:
        return -1

    path: list[Coord] = []
    current = end
    while current != start:
        path.append(current)
        current = previous[current[0]][current[1]]

    path.append(start)
    path.reverse()
    return path
