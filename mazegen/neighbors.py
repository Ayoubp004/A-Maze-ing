"""Maze grid, walls and neighboring cells."""

import random

from .pattern import get_reserved_cells

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class MazeGrid:
    """Store the grid and manage connections between cells."""

    def __init__(self, width: int, height: int,
                 seed: int | None = None) -> None:
        """Initialize the maze dimensions, seed, grid and reserved cells."""
        if width <= 0 or height <= 0:
            raise ValueError("Maze dimensions must be greater than 0.")
        self.width = width
        self.height = height
        self.seed = seed
        self.grid = self.create_grid()
        self.reserved = self.get_reserved_cells()

    def create_grid(self) -> list[list[int]]:
        """Create a grid with all four walls closed in every cell."""
        grid = []
        for x in range(0, self.height):
            row = []
            for y in range(0, self.width):
                row.append(15)
            grid.append(row)

        return grid

    def get_reserved_cells(self) -> set[tuple[int, int]]:
        """Return the cells occupied by the 42 pattern."""
        return get_reserved_cells(self.width, self.height)

    def is_valid_cell(self, x: int, y: int) -> bool:
        """Check whether the coordinates are within the maze bounds."""
        if 0 > x or x >= self.width or y < 0 or y >= self.height:
            return False
        return True

    def get_neighbors(self,
                      x: int,
                      y: int) -> list[tuple[int, int]]:
        """Return the valid neighboring cells of a given cell."""
        if not self.is_valid_cell(x, y):
            return []
        neighbor = []
        if self.is_valid_cell(x, y + 1):
            south = (x, y + 1)
            neighbor.append(south)
        if self.is_valid_cell(x - 1, y):
            west = (x - 1, y)
            neighbor.append(west)
        if self.is_valid_cell(x + 1, y):
            east = (x + 1, y)
            neighbor.append(east)
        if self.is_valid_cell(x, y - 1):
            north = (x, y - 1)
            neighbor.append(north)
        return neighbor

    def has_wall(self, cell: int, direction: int) -> bool:
        """Check whether a cell has a wall in the given direction."""
        if (cell & direction) != 0:
            return True
        return False

    def remove_wall(self, x: int, y: int, direction: int) -> None:
        """Remove a wall from a cell using bitwise operations."""
        self.grid[y][x] &= ~direction

    def add_wall(self, x: int, y: int, direction: int) -> None:
        """Add a wall to a cell using bitwise operations."""
        self.grid[y][x] |= direction

    def get_direction(self, current: tuple[int, int],
                      neighbor: tuple[int, int]) -> int | None:
        """Return the direction between two cells, or None if invalid."""
        x1, y1 = current
        x2, y2 = neighbor
        x = x1 - x2
        y = y1 - y2
        if (abs(x) == 1 and y == 0):
            if x > 0:
                return WEST
            elif x < 0:
                return EAST
        if (abs(y) == 1 and x == 0):
            if y > 0:
                return NORTH
            elif y < 0:
                return SOUTH
        if (y == 0 and x == 0):
            return 0
        return None

    def get_opposite_direction(self, direction: int) -> int:
        """Return the opposite direction or raise an error if invalid."""
        if direction == 0:
            return 0
        if direction == NORTH:
            return SOUTH
        if direction == EAST:
            return WEST
        if direction == SOUTH:
            return NORTH
        if direction == WEST:
            return EAST
        raise ValueError(f"Invalid direction: {direction}")

    def connect_two_cells(self,
                          current: tuple[int, int],
                          neighbor: tuple[int, int]) -> None:
        """Connect two adjacent cells by removing their shared wall."""
        direction = self.get_direction(current, neighbor)
        if (direction is None or direction == 0):
            return
        opposite = self.get_opposite_direction(direction)
        x1, y1 = current
        x2, y2 = neighbor
        if (self.is_valid_cell(x1, y1) and (self.is_valid_cell(x2, y2))):
            self.remove_wall(x1, y1, direction)
            self.remove_wall(x2, y2, opposite)

    def disconnect_two_cells(self,
                             current: tuple[int, int],
                             neighbor: tuple[int, int]) -> None:
        """Disconnect two adjacent cells by restoring their shared wall."""
        direction = self.get_direction(current, neighbor)
        if direction is None or direction == 0:
            return
        opposite = self.get_opposite_direction(direction)
        x1, y1 = current
        x2, y2 = neighbor
        if self.is_valid_cell(x1, y1) and self.is_valid_cell(x2, y2):
            self.add_wall(x1, y1, direction)
            self.add_wall(x2, y2, opposite)

    def get_accessible_neighbors(self,
                                 x: int,
                                 y: int) -> list[tuple[int, int]]:
        """Return neighboring cells accessible through open walls."""
        neighbors = self.get_neighbors(x, y)
        accessible_neighbors: list[tuple[int, int]] = []
        cell = self.grid[y][x]
        for n in neighbors:
            current = (x, y)
            direction = self.get_direction(current, n)
            if direction is None:
                continue
            if not self.has_wall(cell, direction):
                accessible_neighbors.append(n)
        return accessible_neighbors

    def get_closed_neighbors(self,
                             x: int,
                             y: int) -> list[tuple[int, int]]:
        """Return neighbors separated by walls, excluding reserved cells."""
        current = (x, y)
        if current in self.reserved:
            return []
        neighbors = self.get_neighbors(x, y)
        closed_neighbors: list[tuple[int, int]] = []
        cell = self.grid[y][x]
        for neighbor in neighbors:
            if neighbor not in self.reserved:
                direction = self.get_direction(current, neighbor)
                if direction is None:
                    continue
                if self.has_wall(cell, direction):
                    closed_neighbors.append(neighbor)
        return closed_neighbors

    def get_start_cell(self) -> tuple[int, int]:
        """Return the coordinates of a randomly selected cell."""
        x = random.randrange(self.width)
        y = random.randrange(self.height)
        coordination = (x, y)
        return coordination

    def choose_neighbor(self, neighbor: list[tuple[int, int]]
                        ) -> tuple[int, int] | None:
        """Choose a random neighbor or return None if none exist."""
        if not neighbor:
            return None
        random_choose = random.choice(neighbor)
        return random_choose

    def get_unvisited_neighbors(self,
                                neighbors: list[tuple[int, int]],
                                visited: set[tuple[int, int]],
                                ) -> list[tuple[int, int]]:
        """Return neighboring cells that have not been visited."""
        unvisited: list[tuple[int, int]] = []
        for n in neighbors:
            if n not in visited:
                unvisited.append(n)
        return unvisited
