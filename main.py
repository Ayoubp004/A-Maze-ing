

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


def main() -> None:
    grid = create_grid(4, 4)
    print(grid)
    print("wall opening...")
    grid[1][1] &= ~EAST
    grid[1][2] &= ~WEST
    grid[1][2] &= ~SOUTH
    grid[2][2] &= ~NORTH
    grid[2][2] &= ~EAST
    grid[2][3] &= ~WEST

    print(grid)


main()
