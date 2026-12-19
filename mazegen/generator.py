"""Generate mazes using randomized depth-first search."""

import random

from . import exporter, solver, validator
from .neighbors import EAST, NORTH, SOUTH, WEST, MazeGrid

__all__ = ["MazeGenerator", "NORTH", "EAST", "SOUTH", "WEST"]


class MazeGenerator(MazeGrid):
    """Generate, solve and export perfect or non-perfect mazes."""

    def mark_visited(self, visited: set[tuple[int, int]],
                     current: tuple[int, int]) -> None:
        """Add the current cell to the set of visited cells."""
        visited.add(current)

    def is_visited(self, visited: set[tuple[int, int]],
                   current: tuple[int, int]) -> bool:
        """Check whether the current cell has already been visited."""
        if current in visited:
            return True
        return False

    def initialize_maze(self) -> tuple[
        tuple[int, int],
        set[tuple[int, int]]
    ]:
        """Reset the grid and initialize the start cell and visited set."""
        self.grid = self.create_grid()
        start = self.get_start_cell()
        while start in self.reserved:
            start = self.get_start_cell()
        visited = set()
        visited.update(self.reserved)
        self.mark_visited(visited, start)
        return start, visited

    def generate(self, perfect: bool = True) -> None:
        """Generate a perfect or non-perfect maze using randomized DFS."""
        if self.seed is not None:
            random.seed(self.seed)
        if perfect is False and (self.width - 1) * (self.height - 1) < 2:
            raise ValueError("Maze is too small "
                             "to generate a non-perfect maze.")
        start, visited = self.initialize_maze()
        current = start
        stack = []
        while len(visited) < self.width * self.height:
            x, y = current
            neighbors = self.get_neighbors(x, y)
            unvisited_neighbors = self.get_unvisited_neighbors(neighbors,
                                                               visited)
            random_neighbor = self.choose_neighbor(unvisited_neighbors)
            if random_neighbor is not None:
                stack.append(current)
                self.connect_two_cells(current, random_neighbor)
                self.mark_visited(visited, random_neighbor)
                current = random_neighbor
            else:
                if stack:
                    current = stack.pop()
                else:
                    raise RuntimeError("Maze generation failed: "
                                       "unreachable cells remaining")

        if not perfect:
            self.create_cycles(10)
            self.remove_dead_ends()
            cycles = self.count_cycles()
            if cycles < 2:
                raise RuntimeError("Failed to generate at least "
                                   "two independent cycles.")

    def create_cycle(self) -> bool:
        """Attempt to create a cycle without forming a large open area."""
        start = self.get_start_cell()
        x, y = start
        closed_neighbors = self.get_closed_neighbors(x, y)
        neighbor = self.choose_neighbor(closed_neighbors)
        attemps = 0
        while neighbor is None and attemps < 100:
            start = self.get_start_cell()
            x, y = start
            closed_neighbors = self.get_closed_neighbors(x, y)
            neighbor = self.choose_neighbor(closed_neighbors)
            attemps += 1
        if neighbor is not None:
            self.connect_two_cells(start, neighbor)
            if self.has_open_area():
                self.disconnect_two_cells(start, neighbor)
                return False
            return True
        return False

    def create_cycles(self,
                      count: int) -> int:
        """Attempt to create the requested number of cycles."""
        created = 0
        attempts = 0
        while created < count and attempts < 100:
            if self.create_cycle():
                created += 1
            attempts += 1
        return created

    def remove_dead_end(self, x: int, y: int) -> bool:
        """Attempt to remove a dead end without creating an open area."""
        closed_neighbors = self.get_closed_neighbors(x,  y)
        for neighbor in closed_neighbors:
            self.connect_two_cells((x, y), neighbor)
            if self.has_open_area():
                self.disconnect_two_cells((x, y), neighbor)
            else:
                return True
        return False

    def remove_dead_ends(self) -> int:
        """Attempt to remove dead ends and return the number removed."""
        counter = 0
        dead_end = self.get_dead_ends()
        for n in dead_end:
            x, y = n
            if self.is_dead_end(x, y):
                if self.remove_dead_end(x, y):
                    counter += 1
        return counter

    def has_open_area(self) -> bool:
        """Check whether the maze contains a fully open 3x3 area."""
        return validator.has_open_area(self)

    def is_open_area(self, x: int, y: int,) -> bool:
        """Check for a fully open 3x3 area starting at the given cell."""
        return validator.is_open_area(self, x, y)

    def is_dead_end(self, x: int, y: int) -> bool:
        """Check whether a cell has exactly one accessible neighbor."""
        return validator.is_dead_end(self, x, y)

    def get_dead_ends(self) -> list[tuple[int, int]]:
        """Return the coordinates of all dead-end cells in the maze."""
        return validator.get_dead_ends(self)

    def count_edges(self) -> int:
        """Count open connections between cells without counting twice."""
        return validator.count_edges(self)

    def count_cycles(self) -> int:
        """Count independent cycles in a connected maze."""
        return validator.count_cycles(self)

    def solve(self,
              entry: tuple[int, int],
              exit: tuple[int, int]) -> list[tuple[int, int]]:
        """Find the shortest path between entry and exit using BFS."""
        return solver.solve(self, entry, exit)

    def to_hex(self) -> str:
        """Convert the maze grid into a hexadecimal string."""
        return exporter.to_hex(self)

    def path_to_directions(self, path: list[tuple[int, int]]) -> str:
        """Convert a path into cardinal directions and reject invalid steps."""
        return exporter.path_to_directions(self, path)
