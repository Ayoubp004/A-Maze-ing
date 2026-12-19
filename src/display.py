from mazegen.generator import MazeGenerator, NORTH, EAST, SOUTH, WEST
import os


def clear_screen() -> None:
    """Clear the terminal screen."""
    os.system("clear")


def render_maze(maze: MazeGenerator,
                entry: tuple[int, int],
                exit: tuple[int, int],
                path: list[tuple[int, int]],
                show_path: bool = True,
                wall_color: str = "Default",
                pattern_color: str = "Magenta") -> None:
    """Display the maze, entry, exit and optional path with colors."""
    color: dict[str, str] = {
        "Red": "\033[31m",
        "Green": "\033[32m",
        "Yellow": "\033[33m",
        "Blue": "\033[34m",
        "Magenta": "\033[35m",
        "Cyan": "\033[36m",
        "Default": "\033[0m"
    }

    clear_screen()
    for y in range(maze.height):
        for cell in maze.grid[y]:
            if maze.has_wall(cell, NORTH):
                print(color[wall_color] + "╋━━━" + color["Default"], end="")
            else:
                print(color[wall_color] + "╋   " + color["Default"], end="")
        print(color[wall_color] + "╋" + color["Default"])

        for x, cell in enumerate(maze.grid[y]):
            if maze.has_wall(cell, WEST):
                print(color[wall_color] + "┃" + color["Default"], end="")
            else:
                print(" ", end="")

            if (x, y) == entry:
                print(" E ", end="")
            elif (x, y) == exit:
                print(" X ", end="")
            elif (x, y) in path and show_path:
                print("\033[38;2;0;128;128m" + " ■ ", end="")
            elif (cell == 15):
                print(color[pattern_color] + "███" + color["Default"], end="")
            else:
                print("   ", end="")

        cell = maze.grid[y][-1]
        if maze.has_wall(cell, EAST):
            print(color[wall_color] + "┃" + color["Default"], end="")
        else:
            print(" ", end="")
        print()

    for cell in maze.grid[-1]:
        if maze.has_wall(cell, SOUTH):
            print(color[wall_color] + "╋━━━" + color["Default"], end="")
        else:
            print(color[wall_color] + "╋   " + color["Default"], end="")
    print(color[wall_color] + "╋" + color["Default"])
    if not maze.reserved:
        print("Warning: Maze is too small "
              "to display the 42 pattern!!!")
