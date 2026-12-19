"""Shortest paths through the maze."""

from collections import deque

from .neighbors import MazeGrid


def solve(maze: MazeGrid, entry: tuple[int, int],
          exit: tuple[int, int]) -> list[tuple[int, int]]:
    """Find the shortest path between entry and exit using BFS."""
    positions: list[tuple[int, int]] = [entry, exit]
    for n in positions:
        x, y = n
        if not maze.is_valid_cell(x, y):
            raise ValueError(f"{n} is out of maze bounds.")
        if n in maze.reserved:
            raise ValueError(f"Position {n} is inside the 42 pattern.")
    if entry == exit:
        raise ValueError("ENTRY and EXIT must be different.")
    queue: deque[tuple[int, int]] = deque()
    queue.append(entry)
    visited: set[tuple[int, int]] = set()
    visited.add(entry)
    parents: dict[tuple[int, int], tuple[int, int]] = {}
    while queue:
        current = queue.popleft()
        x, y = current
        neighbors = maze.get_accessible_neighbors(x, y)
        for neighbor in neighbors:
            if neighbor not in visited:
                parents[neighbor] = current
                visited.add(neighbor)
                queue.append(neighbor)
        if current == exit:
            break
    if exit not in visited:
        raise RuntimeError("No path found between ENTRY and EXIT")
    current = exit
    path: list[tuple[int, int]] = []
    while (current != entry):
        path.append(current)
        current = parents[current]
    path.append(entry)
    path.reverse()
    return path
