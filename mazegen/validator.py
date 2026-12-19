"""Check maze topology and open areas."""

from .neighbors import EAST, SOUTH, MazeGrid


def has_open_area(maze: MazeGrid) -> bool:
    """Check whether the maze contains a fully open 3x3 area."""
    for x in range(0, maze.width):
        for y in range(0, maze.height):
            if is_open_area(maze, x, y):
                return True
    return False


def is_open_area(maze: MazeGrid, x: int, y: int) -> bool:
    """Check for a fully open 3x3 area starting at the given cell."""
    if x + 2 < maze.width and y + 2 < maze.height:
        for i in range(0, 3):
            for j in range(0, 3):
                cell = maze.grid[y + j][x + i]
                if maze.has_wall(cell, EAST) and i < 2:
                    return False
                if maze.has_wall(cell, SOUTH) and j < 2:
                    return False
        return True
    return False


def is_dead_end(maze: MazeGrid, x: int, y: int) -> bool:
    """Check whether a cell has exactly one accessible neighbor."""
    accessible_neighbors = maze.get_accessible_neighbors(x, y)
    if len(accessible_neighbors) == 1:
        return True
    return False


def get_dead_ends(maze: MazeGrid) -> list[tuple[int, int]]:
    """Return the coordinates of all dead-end cells in the maze."""
    dead_end: list[tuple[int, int]] = []
    for x in range(0, maze.width):
        for y in range(0, maze.height):
            if is_dead_end(maze, x, y):
                dead_end.append((x, y))

    return dead_end


def count_edges(maze: MazeGrid) -> int:
    """Count open connections between cells without counting twice."""
    counter = 0
    for y in range(0, maze.height):
        for x in range(0, maze.width):
            if not maze.has_wall(maze.grid[y][x], EAST):
                counter += 1
            if not maze.has_wall(maze.grid[y][x], SOUTH):
                counter += 1
    return counter


def count_cycles(maze: MazeGrid) -> int:
    """Count independent cycles in a connected maze."""
    edge = count_edges(maze)
    vertices = maze.width * maze.height - len(maze.reserved)
    cycles = edge - vertices + 1
    return cycles
