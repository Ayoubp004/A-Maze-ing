from mazegen.generator import MazeGenerator, NORTH, EAST, SOUTH, WEST

from collections import deque


def validate_connectivity(maze: MazeGenerator,
                          entry: tuple[int, int]) -> bool:

    queue: deque[tuple[int, int]] = deque()
    visited: set[tuple[int, int]] = set()
    queue.append(entry)
    visited.add(entry)

    while queue:
        current = queue.popleft()
        x, y = current
        accessible_neighbors = maze.get_accessible_neighbors(x, y)
        for neighbor in accessible_neighbors:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

    expected = maze.width * maze.height - len(maze.reserved)
    return expected == len(visited)


def validate_walls(maze: MazeGenerator) -> bool:

    for y in range(0, maze.height):
        for x in range(0, maze.width):
            if maze.width > x + 1:
                if (maze.has_wall(maze.grid[y][x], EAST)
                        != maze.has_wall(maze.grid[y][x + 1], WEST)):
                    return False
            if maze.height > y + 1:
                if (maze.has_wall(maze.grid[y][x], SOUTH)
                        != maze.has_wall(maze.grid[y + 1][x], NORTH)):
                    return False

    return True


def validate_borders(maze: MazeGenerator) -> bool:

    for x in range(0, maze.width):
        if (not maze.has_wall(maze.grid[0][x], NORTH)
                or not maze.has_wall(maze.grid[maze.height - 1][x], SOUTH)):
            return False
    for y in range(0, maze.height):
        if (not maze.has_wall(maze.grid[y][0], WEST)
                or not maze.has_wall(maze.grid[y][maze.width - 1], EAST)):
            return False

    return True


def validate_reserved_cells(maze: MazeGenerator) -> bool:
    for current in maze.reserved:
        x, y = current
        if maze.grid[y][x] != 15:
            return False
    return True


def validate_corners_and_center(maze: MazeGenerator) -> bool:
    width = maze.width
    height = maze.height
    corner: list[tuple[int, int]] = [(0, 0), (width - 1, 0),
                                     (width // 2, height // 2),
                                     (0, height - 1), (width - 1, height - 1)]
    for position in corner:
        x, y = position
        accessible_neighbors = maze.get_accessible_neighbors(x, y)
        if len(accessible_neighbors) == 0:
            return False
    return True


def count_edges(maze: MazeGenerator) -> int:
    counter = 0
    for y in range(0, maze.height):
        for x in range(0, maze.width):
            if not maze.has_wall(maze.grid[y][x], EAST):
                counter += 1
            if not maze.has_wall(maze.grid[y][x], SOUTH):
                counter += 1
    return counter


def count_cycles(maze: MazeGenerator) -> int:

    edge = count_edges(maze)
    vertices = maze.width * maze.height - len(maze.reserved)
    cycles = edge - vertices + 1
    return cycles

