import random
from collections import deque

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class MazeGenerator:
    def __init__(self, width: int, height: int,
                 seed: int | None = None) -> None:
        self.width = width
        self.height = height
        self.seed = seed
        self.grid = self.create_grid()
        self.reserved = self.get_reserved_cells()

    def create_grid(self) -> list[list[int]]:
        grid = []
        for x in range(0, self.height):
            row = []
            for y in range(0, self.width):
                row.append(15)
            grid.append(row)

        return grid

    def get_reserved_cells(self) -> set[tuple[int, int]]:
        if self.width < 9 or self.height < 7:
            print("Warning: Maze is too small "
                  "to display the 42 pattern")
            return set()
        cells: set[tuple[int, int]] = set()
        cells.add((0, 0))
        cells.add((0, 1))
        cells.add((2, 2))
        cells.add((1, 2))
        cells.add((2, 3))
        cells.add((2, 4))
        cells.add((0, 2))
        cells.add((4, 0))
        cells.add((5, 0))
        cells.add((6, 0))
        cells.add((6, 1))
        cells.add((6, 2))
        cells.add((5, 2))
        cells.add((4, 2))
        cells.add((4, 3))
        cells.add((4, 4))
        cells.add((5, 4))
        cells.add((6, 4))
        offset_x = (self.width - 7) // 2
        offset_y = (self.height - 5) // 2
        reversed: set[tuple[int, int]] = set()
        for x, y in cells:
            reversed.add((x + offset_x, y + offset_y))
        return reversed

    def is_valid_cell(self, x: int, y: int) -> bool:
        if 0 > x or x >= self.width or y < 0 or y >= self.height:
            return False
        return True

    def get_neighbors(self,
                      x: int,
                      y: int) -> list[tuple[int, int]]:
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
        if (cell & direction) != 0:
            return True
        return False

    def remove_wall(self, x: int, y: int, direction: int) -> None:
        self.grid[y][x] &= ~direction

    def add_wall(self, x: int, y: int, direction: int) -> None:
        self.grid[y][x] |= direction

    def get_direction(self, current: tuple[int, int],
                      neighbor: tuple[int, int]) -> int | None:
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

    def connect_two_cells(self,
                          current: tuple[int, int],
                          neighbor: tuple[int, int]) -> None:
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
        x = random.randrange(self.width)
        y = random.randrange(self.height)
        coordination = (x, y)
        return coordination

    def choose_neighbor(self, neighbor: list[tuple[int, int]]
                        ) -> tuple[int, int] | None:
        if not neighbor:
            return None
        random_choose = random.choice(neighbor)
        return random_choose

    def mark_visited(self, visited: set[tuple[int, int]],
                     current: tuple[int, int]) -> None:
        visited.add(current)

    def is_visited(self, visited: set[tuple[int, int]],
                   current: tuple[int, int]) -> bool:
        if current in visited:
            return True
        return False

    def get_unvisited_neighbors(self,
                                neighbors: list[tuple[int, int]],
                                visited: set[tuple[int, int]],
                                ) -> list[tuple[int, int]]:
        unvisited: list[tuple[int, int]] = []
        for n in neighbors:
            if n not in visited:
                unvisited.append(n)
        return unvisited

    def initialize_maze(self) -> tuple[
        tuple[int, int],
        set[tuple[int, int]]
    ]:

        self.grid = self.create_grid()
        start = self.get_start_cell()
        while start in self.reserved:
            start = self.get_start_cell()
        visited = set()
        visited.update(self.reserved)
        self.mark_visited(visited, start)
        return start, visited

    def has_open_area(self) -> bool:
        for x in range(0, self.width):
            for y in range(0, self.height):
                if self.is_open_area(x, y):
                    return True
        return False

    def is_open_area(self, x: int, y: int,) -> bool:

        if x + 2 < self.width and y + 2 < self.height:
            for i in range(0, 3):
                for j in range(0, 3):
                    cell = self.grid[y + j][x + i]
                    if self.has_wall(cell, EAST) and i < 2:
                        return False
                    if self.has_wall(cell, SOUTH) and j < 2:
                        return False
            return True
        return False

    def create_cycle(self) -> bool:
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
        created = 0
        attempts = 0
        while created < count and attempts < 100:
            if self.create_cycle():
                created += 1
            attempts += 1
        return created

    def is_dead_end(self, x: int, y: int) -> bool:

        accessible_neighbors = self.get_accessible_neighbors(x, y)
        if len(accessible_neighbors) == 1:
            return True
        return False

    def get_dead_ends(self) -> list[tuple[int, int]]:
        dead_end: list[tuple[int, int]] = []
        for x in range(0, self.width):
            for y in range(0, self.height):
                if self.is_dead_end(x, y) is True:
                    dead_end.append((x, y))

        return dead_end

    def remove_dead_end(self, x: int, y: int) -> bool:
        closed_neighbors = self.get_closed_neighbors(x,  y)
        for neighbor in closed_neighbors:
            self.connect_two_cells((x, y), neighbor)
            if self.has_open_area():
                self.disconnect_two_cells((x, y), neighbor)
            else:
                return True
        return False

    def remove_dead_ends(self) -> int:

        counter = 0
        dead_end = self.get_dead_ends()
        for n in dead_end:
            x, y = n
            if self.is_dead_end(x, y):
                if self.remove_dead_end(x, y):
                    counter += 1
        return counter

    def solve(self,
              entry: tuple[int, int],
              exit: tuple[int, int]) -> list[tuple[int, int]]:

        queue: deque[tuple[int, int]] = deque()
        queue.append(entry)
        visited: set[tuple[int, int]] = set()
        visited.add(entry)
        parents: dict[tuple[int, int], tuple[int, int]] = {}
        while queue:
            current = queue.popleft()
            x, y = current
            neighbors = self.get_accessible_neighbors(x, y)
            for neighbor in neighbors:
                if neighbor not in visited:
                    parents[neighbor] = current
                    visited.add(neighbor)
                    queue.append(neighbor)
            if current == exit:
                print("EXIT reached!")
                break
        if exit not in visited:
            raise RuntimeError("No path found between ENTRY and EXIT")
        current = exit
        path: list[tuple[int, int]] = []
        while (current != entry):
            path.append(current)
            current = parents[current]
        path.append(entry)
        print(path)
        path.reverse()
        return path

    def generate(self, perfect: bool = True) -> None:
        if self.seed is not None:
            random.seed(self.seed)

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

    def to_hex(self) -> str:
        base_16 = ["0", "1", "2", "3", "4", "5", "6", "7",
                   "8", "9", "A", "B", "C", "D", "E", "F"]
        result = ""
        for y in range(0, self.height):
            for x in range(0, self.width):
                result += base_16[self.grid[y][x]]
            result += "\n"
        return result

    def path_to_directions(self, path: list[tuple[int, int]]) -> str:
        result = ""
        for i in range(0, len(path) - 1):
            current = path[i]
            neighbor = path[i + 1]
            direction = self.get_direction(current, neighbor)
            if direction == NORTH:
                result += "N"
            elif direction == EAST:
                result += "E"
            elif direction == WEST:
                result += "W"
            elif direction == SOUTH:
                result += "S"
        return result
