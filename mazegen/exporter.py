"""Encode maze walls and paths for the output file."""

from .neighbors import EAST, NORTH, SOUTH, WEST, MazeGrid


def to_hex(maze: MazeGrid) -> str:
    """Encode each row as hexadecimal wall masks."""
    return "".join("".join(f"{cell:X}" for cell in row) + "\n"
                   for row in maze.grid)


def path_to_directions(maze: MazeGrid, path: list[tuple[int, int]]) -> str:
    """Convert adjacent path steps to cardinal directions."""
    letters = {NORTH: "N", EAST: "E", SOUTH: "S", WEST: "W"}
    result = []
    for current, neighbor in zip(path, path[1:]):
        direction = maze.get_direction(current, neighbor)
        if direction is None or direction not in letters:
            raise ValueError(f"Invalid path step: {current} -> {neighbor}")
        result.append(letters[direction])
    return "".join(result)
