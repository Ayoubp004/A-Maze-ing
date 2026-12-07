import random
from collections import deque


NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def create_grid(width: int, height: int) -> list[list[int]]:  #
    grid = []
    for x in range(0, height):
        row = []
        for y in range(0, width):
            row.append(15)
        grid.append(row)

    return grid


def remove_wall(grid: list[list[int]], x: int, y: int, direction: int) -> None:  #
    grid[y][x] &= ~direction


def connect_cells(grid: list[list[int]], x: int, y: int) -> None:
    if (not is_valid_cell(grid, x, y)
            or not is_valid_cell(grid, x + 1, y)):
        print(f"Invalid connection of cells : [{x}][{y}] and [{x + 1}][{y}]")
        return
    remove_wall(grid, x, y, EAST)
    remove_wall(grid, x + 1, y, WEST)


def connect_down(grid: list[list[int]], x: int, y: int) -> None:
    if (not is_valid_cell(grid, x, y)
            or not is_valid_cell(grid, x, y + 1)):
        print(f"Invalid connection of cells : [{x}][{y}] and [{x}][{y + 1}]")
        return
    remove_wall(grid, x, y, SOUTH)
    remove_wall(grid, x, y + 1, NORTH)


def is_valid_cell(grid: list[list[int]], x: int, y: int) -> bool:  #
    width = len(grid[0])
    height = len(grid)
    if 0 > x or x >= width or y < 0 or y >= height:
        return False
    return True


def get_neighbors(grid: list[list[int]], x: int,  #
                  y: int) -> list[tuple[int, int]]:
    if not is_valid_cell(grid, x, y):
        return []
    neighbor = []
    if is_valid_cell(grid, x, y + 1):
        south = (x, y + 1)
        neighbor.append(south)
    if is_valid_cell(grid, x - 1, y):
        west = (x - 1, y)
        neighbor.append(west)
    if is_valid_cell(grid, x + 1, y):
        east = (x + 1, y)
        neighbor.append(east)
    if is_valid_cell(grid, x, y - 1):
        north = (x, y - 1)
        neighbor.append(north)
    return neighbor


def choose_neighbor(neighbor: list[tuple[int, int]]) -> tuple[int, int] | None:  #
    if not neighbor:
        return None
    random_choose = random.choice(neighbor)
    return random_choose


def get_unvisited_neighbors(  #
        neighbors: list[tuple[int, int]],
        visited: set[tuple[int, int]],
) -> list[tuple[int, int]]:
    unvisited: list[tuple[int, int]] = []
    for n in neighbors:
        if n not in visited:
            unvisited.append(n)
    return unvisited


def get_direction(current: tuple[int, int],
                  neighbor: tuple[int, int]) -> int | None:
    x1, y1 = current
    x2, y2 = neighbor
    x = x1 - x2
    y = y1 - y2
    if (abs(x) == 1 and y == 0):
        if x > 0:
            return 8
        elif x < 0:
            return 2
    if (abs(y) == 1 and x == 0):
        if y > 0:
            return 1
        elif y < 0:
            return 4
    if (y == 0 and x == 0):
        return 0
    return None


def get_opposite_direction(direction: int) -> int:  #
    if direction == 0:
        return 0
    if direction == 1:
        return 4
    if direction == 2:
        return 8
    if direction == 4:
        return 1
    if direction == 8:
        return 2


def connect_two_cells(grid: list[list[int]],  #
                      current: tuple[int, int],
                      neighbor: tuple[int, int]) -> None:
    direction = get_direction(current, neighbor)
    if (direction is None or direction == 0):
        return
    opposite = get_opposite_direction(direction)
    x1, y1 = current
    x2, y2 = neighbor
    if (is_valid_cell(grid, x1, y1) and (is_valid_cell(grid, x2, y2))):
        remove_wall(grid, x1, y1, direction)
        remove_wall(grid, x2, y2, opposite)


def mark_visited(visited: set[tuple[int, int]],  #
                 current: tuple[int, int]) -> None:
    visited.add(current)


def is_visited(visited: set[tuple[int, int]],  #
               current: tuple[int, int]) -> bool:
    if current in visited:
        return True
    return False


def get_start_cell(width: int, height: int) -> tuple[int, int]:
    x = random.randrange(width)
    y = random.randrange(height)
    coordination = (x, y)
    return coordination


def has_wall(cell: int, direction: int) -> bool:  #
    if (cell & direction) != 0:
        return True
    return False


def get_closed_neighbors(grid: list[list[int]],  #
                         reserved: set[tuple[int, int]],
                         x: int,
                         y: int) -> list[tuple[int, int]]:
    current = (x, y)
    if current in reserved:
        return []
    neighbors = get_neighbors(grid, x, y)
    closed_neighbors: list[tuple[int, int]] = []
    cell = grid[y][x]
    for neighbor in neighbors:
        if neighbor not in reserved:
            direction = get_direction(current, neighbor)
            if direction is None:
                continue
            if has_wall(cell, direction):
                closed_neighbors.append(neighbor)
    return closed_neighbors


def initialize_maze(width, height) -> tuple[  #
    list[list[int]],
    tuple[int, int],
    set[tuple[int, int]]
]:
    reserved = get_reserved_cells(width, height)
    grid = create_grid(width, height)
    start = get_start_cell(width, height)
    while start in reserved:
        start = get_start_cell(width, height)
    visited = set()
    visited.update(reserved)
    mark_visited(visited, start)
    return grid, start, visited


def render_maze(grid: list[list[int]],  #
                entry: tuple[int, int],
                exit: tuple[int, int],
                path: list[tuple[int, int]]) -> None:
    height = len(grid)
    for y in range(height):
        for cell in grid[y]:
            if has_wall(cell, NORTH):
                print("╋━━━", end="")
            else:
                print("╋   ", end="")
        print("╋")

        for x, cell in enumerate(grid[y]):
            if has_wall(cell, WEST):
                print("┃", end="")
            else:
                print(" ", end="")

            if (x, y) == entry:
                print(" E ", end="")
            elif (x, y) == exit:
                print(" X ", end="")
            elif (x, y) in path:
                print(" ■ ", end="")
            elif (cell == 15):
                print("\033[35m███\033[0m", end="")
            else:
                print("   ", end="")

        cell = grid[y][-1]
        if has_wall(cell, EAST):
            print("┃", end="")
        else:
            print(" ", end="")
        print()

    for cell in grid[-1]:
        if has_wall(cell, SOUTH):
            print("╋━━━", end="")
        else:
            print("╋   ", end="")
    print("╋")


def get_accessible_neighbors(grid: list[list[int]],  #
                             x: int,
                             y: int) -> list[tuple[int, int]]:
    neighbors = get_neighbors(grid, x, y)
    accessible_neighbors: list[tuple[int, int]] = []
    cell = grid[y][x]
    for n in neighbors:
        current = (x, y)
        direction = get_direction(current, n)
        if direction is None:
            continue
        if not has_wall(cell, direction):
            accessible_neighbors.append(n)
    return accessible_neighbors


def bfs(grid: list[list[int]],   #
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
        neighbors = get_accessible_neighbors(grid, x, y)
        for neighbor in neighbors:
            if neighbor not in visited:
                parents[neighbor] = current
                visited.add(neighbor)
                queue.append(neighbor)
        if current == exit:
            print("EXIT reached!")
            break
    current = exit
    path: list[tuple[int, int]] = []
    while (current != entry):
        path.append(current)
        current = parents[current]
    path.append(entry)
    print(path)
    rev_path: list[tuple[int, int]] = reverse_path(path)
    return rev_path


def create_cycle(grid: list[list[int]],  #
                 reserved: set[tuple[int, int]],
                 width: int, height: int) -> bool:
    start = get_start_cell(width, height)
    x, y = start
    closed_neighbors = get_closed_neighbors(grid, reserved, x, y)
    neighbor = choose_neighbor(closed_neighbors)
    attemps = 0
    while neighbor is None and attemps < 100:
        start = get_start_cell(width, height)
        x, y = start
        closed_neighbors = get_closed_neighbors(grid, reserved, x, y)
        neighbor = choose_neighbor(closed_neighbors)
        attemps += 1
    if neighbor is not None:
        connect_two_cells(grid, start, neighbor)
        if has_open_area(grid, width, height):
            disconnect_two_cells(grid, start, neighbor)
            return False
        return True
    return False


def create_cycles(grid: list[list[int]],  #
                  reserved: set[tuple[int, int]],
                  width: int, height: int,
                  count: int) -> int:
    created = 0
    attempts = 0
    while created < count and attempts < 100:
        if create_cycle(grid, reserved, width, height):
            created += 1
        attempts += 1
    return created


def is_open_area(grid: list[list[int]],  #
                 x: int, y: int,
                 width: int, height: int) -> bool:

    if x + 2 < width and y + 2 < height:
        for i in range(0, 3):
            for j in range(0, 3):
                cell = grid[y + j][x + i]
                if has_wall(cell, EAST) and i < 2:
                    return False
                if has_wall(cell, SOUTH) and j < 2:
                    return False
        return True
    return False


def has_open_area(grid: list[list[int]],  #
                  width: int, height: int) -> bool:
    for x in range(0, width):
        for y in range(0, height):
            if is_open_area(grid, x, y, width, height):
                return True

    return False


def add_wall(cell: int, direction: int) -> int:
    return cell | direction


def disconnect_two_cells(grid: list[list[int]],
                         current: tuple[int, int],
                         neighbor: tuple[int, int]) -> None:
    direction = get_direction(current, neighbor)
    opposite = get_opposite_direction(direction)
    x1, y1 = current
    x2, y2 = neighbor
    grid[y1][x1] = add_wall(grid[y1][x1], direction)
    grid[y2][x2] = add_wall(grid[y2][x2], opposite)


def reverse_path(path: list[tuple[int, int]]) -> list[tuple[int, int]]:
    path.reverse()
    return path


def is_dead_end(grid: list[list[int]], x: int, y: int) -> bool:  #

    accessible_neighbors = get_accessible_neighbors(grid, x, y)
    if len(accessible_neighbors) == 1:
        return True
    return False


def get_dead_ends(grid: list[list[int]],
                  width: int, height: int) -> list[tuple[int, int]]:
    dead_end: list[tuple[int, int]] = []
    for x in range(0, width):
        for y in range(0, height):
            if is_dead_end(grid, x, y) is True:
                dead_end.append((x, y))

    return dead_end


def remove_dead_end(grid: list[list[int]], reserved: set[tuple[int, int]],  #
                    x: int, y: int,
                    width: int, height: int) -> bool:
    closed_neighbors = get_closed_neighbors(grid, reserved, x,  y)
    if closed_neighbors == []:
        return False
    for neighbor in closed_neighbors:
        connect_two_cells(grid, (x, y), neighbor)
        if has_open_area(grid, width, height):
            disconnect_two_cells(grid, (x, y), neighbor)
        else:
            return True
    return False


def remove_dead_ends(grid: list[list[int]],  #
                     reserved: set[tuple[int, int]],
                     width: int, height: int) -> int:

    counter = 0
    dead_end = get_dead_ends(grid, width, height)
    for n in dead_end:
        x, y = n
        if is_dead_end(grid, x, y):
            if remove_dead_end(grid, reserved, x, y, width, height):
                counter += 1
    return counter


def validate_corners_and_center(grid: list[list[int]],  #
                                width: int, height: int) -> bool:
    corner: list[tuple[int, int]] = [(0, 0), (width - 1, 0),
                                     (width // 2, height // 2),
                                     (0, height - 1), (width - 1, height - 1)]
    for position in corner:
        x, y = position
        accessible_neighbors = get_accessible_neighbors(grid, x, y)
        if len(accessible_neighbors) == 0:
            return False
    return True


def validate_connectivity(grid: list[list[int]],  #
                          entry: tuple[int, int],
                          reserved: set[tuple[int, int]]) -> bool:

    queue: deque[tuple[int, int]] = deque()
    visited: set[tuple[int, int]] = set()
    queue.append(entry)
    visited.add(entry)

    while queue:
        current = queue.popleft()
        x, y = current
        accessible_neighbors = get_accessible_neighbors(grid, x, y)
        for neighbor in accessible_neighbors:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

    width = len(grid[0])
    height = len(grid)
    expected = width * height - len(reserved)
    return expected == len(visited)


def validate_walls(grid: list[list[int]],  #
                   width: int, height: int) -> bool:

    for y in range(0, height):
        for x in range(0, width):
            if width > x + 1:
                if (has_wall(grid[y][x], EAST)
                        != has_wall(grid[y][x + 1], WEST)):
                    return False
            if height > y + 1:
                if (has_wall(grid[y][x], SOUTH)
                        != has_wall(grid[y + 1][x], NORTH)):
                    return False

    return True


def validate_borders(grid: list[list[int]],  #
                     width: int, height: int) -> bool:

    for x in range(0, width):
        if (not has_wall(grid[0][x], NORTH)
                or not has_wall(grid[height - 1][x], SOUTH)):
            return False
    for y in range(0, height):
        if (not has_wall(grid[y][0], WEST)
                or not has_wall(grid[y][width - 1], EAST)):
            return False

    return True


def validate_reserved_cells(grid: list[list[int]],  #
                            reserved: set[tuple[int, int]]) -> bool:
    for current in reserved:
        x, y = current
        if grid[y][x] != 15:
            return False
    return True


def count_edges(grid: list[list[int]],  #
                width: int, height: int) -> int:
    counter = 0
    for y in range(0, height):
        for x in range(0, width):
            if not has_wall(grid[y][x], EAST):
                counter += 1
            if not has_wall(grid[y][x], SOUTH):
                counter += 1
    return counter


def count_cycles(grid: list[list[int]],  #
                 reserved: set[tuple[int, int]],
                 width: int, height: int) -> int:

    edge = count_edges(grid, width, height)
    vertices = width * height - len(reserved)
    cycles = edge - vertices + 1
    return cycles


def get_reserved_cells(width: int, height: int) -> set[tuple[int, int]]:  #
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
    offset_x = (width - 7) // 2
    offset_y = (height - 5) // 2
    reversed: set[tuple[int, int]] = set()
    for x, y in cells:
        reversed.add((x + offset_x, y + offset_y))
    return reversed


def reading(file_name: str) -> dict[str, str] | None:  #
    try:
        with open(file_name, "r") as file:
            result: dict[str, str] = {}
            for line in file:
                line = line.strip()
                if line == "" or line.startswith('#'):
                    continue
                line = line.split("=")
                result[line[0]] = line[1]
    except FileNotFoundError as error:
        print(error)
        return None
    except PermissionError as error:
        print(error)
        return None
    except IsADirectoryError as error:
        print(error)
        return None
    return result


def main() -> None:

    config = reading("config.txt")
    if config is None:
        return

    width = int(config["WIDTH"])
    height = int(config["HEIGHT"])

    grid, start, visited = initialize_maze(width, height)

    x, y = config["ENTRY"].split(",")
    x = int(x)
    y = int(y)
    if is_valid_cell(grid, x, y):
        entry = (x, y)
    else:
        print("Invalid ENTRY coordinates")
        return
    x, y = config["EXIT"].split(",")
    x = int(x)
    y = int(y)
    if is_valid_cell(grid, x, y):
        exit = (x, y)
    else:
        print("Invalid EXIT coordinates")
        return
    if entry == exit:
        print("ENTRY and EXIT cannot be the same")
        return

    print(f"WIDTH: {width}")
    print(f"HEIGHT: {height}")
    print(entry)
    print(exit)

    reserved = get_reserved_cells(width, height)
    #
    opperations = 0
    current = start
    stack = []
    while len(visited) < width * height:
        x, y = current
        neighbors = get_neighbors(grid, x, y)
        unvisited_neighbors = get_unvisited_neighbors(neighbors, visited)
        random_neighbor = choose_neighbor(unvisited_neighbors)
        if random_neighbor is not None:
            stack.append(current)
            connect_two_cells(grid, current, random_neighbor)
            mark_visited(visited, random_neighbor)
            current = random_neighbor
            opperations = opperations + 1
        else:
            if stack:
                current = stack.pop()
    #
    count = 10
    if config["PERFECT"] == "False":
        cycles = create_cycles(grid, reserved, width, height, count)
        print(f"Cycles: {cycles}")
        dead_ends = get_dead_ends(grid, width, height)
        print(f"Dead-ends befor: {dead_ends}")
        print(f"Total dead-ends befor: {len(dead_ends)}")
        removed = remove_dead_ends(grid, reserved, width, height)
        print(f"Removed dead ends: {removed}")
        dead_ends = get_dead_ends(grid, width, height)
        print(f"Dead-ends after: {dead_ends}")
        print(f"Total dead-ends after: {len(dead_ends)}")

    has_open = has_open_area(grid, width, height)
    print(f"has_open: {has_open}")
    print(f"Operations {opperations}")
    print(f"visited : {len(visited)}/{width * height}")
    #print(grid)
    directions = [NORTH, EAST, SOUTH, WEST]
    for n in range(0, height):
        for m in range(0, width):
            for j in directions:
                wall = has_wall(grid[n][m], j)
                #print(f"wall ({m}, {n}) | direction {j} | wall: {wall}")
    path = bfs(grid, entry, exit)
    render_maze(grid, entry, exit, path)
    accessible_neighbors = get_accessible_neighbors(grid, 0, 0)
    print(accessible_neighbors)
    bfs(grid, entry, exit)
    dead_ends = get_dead_ends(grid, width, height)
    print(f"Dead-ends: {dead_ends}")
    print(f"Total dead-ends: {len(dead_ends)}")
    connected = validate_corners_and_center(grid, width, height)
    print(f"Full connectivity: {connected}")
    walls = validate_walls(grid, width, height)
    print(f"Wall consistency: {walls}")
    borders = validate_borders(grid, width, height)
    print(f"External borders valid: {borders}")
    reserved_valid = validate_reserved_cells(grid, reserved)
    print(f"Reserved cells valid: {reserved_valid}")
    cycles = count_cycles(grid, reserved, width, height)
    print(f"Independent cycles: {cycles}")















def main_test():

    grid, start, visited = initialize_maze(3, 4)

    print(grid)
    x, y = start
    neighbors = get_neighbors(grid, 1, 1)



















    print("wall opening...")
    connect_cells(grid, 1, 1)
    connect_down(grid, 2, 1)
    connect_cells(grid, 2, 2)
    print(grid)
    print("geting neighbors...")
    neighbors = get_neighbors(grid, 1, 1)
    print(get_neighbors(grid, 0, 0))
    print(get_neighbors(grid, 1, 1))
    print(get_neighbors(grid, 2, 2))
    rndm = choose_neighbor(get_neighbors(grid, 0, 0))
    print(rndm)
    print(f"visited: {visited}")
    unvisited = get_unvisited_neighbors(neighbors, visited)
    print(f"unvisited neighbors: {unvisited}")
    direction = get_direction((1, 1), (1, 2))
    print(direction)
    connect_two_cells(grid, (0, 0), (1, 0))
    print(grid)
    print(f"start: {start}")   



main()
