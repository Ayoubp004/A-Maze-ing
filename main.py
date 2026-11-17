import random


NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def create_grid(width: int, height: int) -> list[list[int]]:
    grid = []
    for x in range(0, height):
        row = []
        for y in range(0, width):
            row.append(15)
        grid.append(row)

    return grid


def remove_wall(grid: list[list[int]], x: int, y: int, direction: int) -> None:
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


def is_valid_cell(grid: list[list[int]], x: int, y: int) -> bool:
    width = len(grid[0])
    height = len(grid)
    if 0 > x or x >= width or y < 0 or y >= height:
        return False
    return True


def get_neighbors(grid: list[list[int]], x: int,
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


def choose_neighbor(neighbor: list[tuple[int, int]]) -> tuple[int, int] | None:
    random_choose = random.choice(neighbor)
    return random_choose


def main() -> None:

    grid = create_grid(3, 3)

    print(grid)
    print("wall opening...")
    connect_cells(grid, 1, 1)
    connect_down(grid, 2, 1)
    connect_cells(grid, 2, 2)
    print(grid)
    print("geting neighbors...")
    print(get_neighbors(grid, 0, 0))
    print(get_neighbors(grid, 1, 1))
    print(get_neighbors(grid, 2, 2))
    rndm = choose_neighbor(get_neighbors(grid, 0, 0))
    print(rndm)


main()
