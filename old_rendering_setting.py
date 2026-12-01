def render_maze(grid: list[list[int]],
                entry: tuple[int, int],
                exit: tuple[int, int],
                path: list[tuple[int, int]]) -> None:
    height = len(grid)
    for y in range(height):
        for cell in grid[y]:
            if has_wall(cell, NORTH):
                print("+---", end="")
            else:
                print("+   ", end="")
        print("+")

        for x, cell in enumerate(grid[y]):
            if has_wall(cell, WEST):
                print("|", end="")
            else:
                print(" ", end="")

            if (x, y) == entry:
                print(" E ", end="")
            elif (x, y) == exit:
                print(" X ", end="")
            elif (x, y) in path:
                print(" * ", end="")
            elif (cell == 15):
                print("\033[35m███\033[0m", end="")
            else:
                print("   ", end="")

        cell = grid[y][-1]
        if has_wall(cell, EAST):
            print("|", end="")
        else:
            print(" ", end="")
        print()

    for cell in grid[-1]:
        if has_wall(cell, SOUTH):
            print("+---", end="")
        else:
            print("+   ", end="")
    print("+")