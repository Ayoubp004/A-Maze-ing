import sys

from mazegen import MazeGenerator
from src.config import reading
from src.display import render_maze
from src.menu import (choose_color, get_choice, get_color_choice,
                      get_color_pattern_choice, get_color_wall_choice)
from src.output import write_output


def main() -> None:
    """Load configuration, generate the maze and handle user interaction."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config_file>")
        return
    config = reading(sys.argv[1])
    if config is None:
        return

    width = int(config["WIDTH"])
    height = int(config["HEIGHT"])
    seed_str = config.get("SEED")
    seed: int | None = None
    if seed_str is not None:
        seed = int(seed_str)
    x, y = config["ENTRY"].split(",")
    entry: tuple[int, int] = (int(x), int(y))
    x, y = config["EXIT"].split(",")
    exit: tuple[int, int] = (int(x), int(y))
    perfect = config["PERFECT"] == "True"
    output = config["OUTPUT_FILE"]
    show_path = True
    try:
        maze = MazeGenerator(width, height, seed)
        maze.generate(perfect)
        path = maze.solve(entry, exit)
    except (ValueError, RuntimeError) as error:
        print(error)
        return

    render_maze(maze, entry, exit, path, show_path)

    try:
        write_output(output, maze, entry, exit, path)
    except OSError as error:
        print(error)
        return
    color = "Default"
    color_pattern = "Magenta"
    while True:
        choice = get_choice()
        if choice not in ["1", "2", "3", "4"]:
            print("Error: Invalid choice. "
                  "Please choose between 1 and 4.")
            continue
        if choice == "1":
            maze.seed = None
            try:
                maze.generate(perfect)
                path = maze.solve(entry, exit)
            except (RuntimeError, ValueError) as error:
                print(error)
                return
            render_maze(maze, entry, exit, path, show_path,
                        color, color_pattern)
            try:
                write_output(output, maze, entry, exit, path)
            except OSError as error:
                print(error)
                return
        elif choice == "2":
            show_path = not show_path
            render_maze(maze, entry, exit, path, show_path,
                        color, color_pattern)
        elif choice == "3":
            render_maze(maze, entry, exit, path, show_path,
                        color, color_pattern)
            menu_choice = get_color_choice()
            if menu_choice not in ["1", "2", "0"]:
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
                print("Error: Invalid choice. "
                      "Please choose between 0 and 2.")

                continue
            if menu_choice == "1":
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
                color_choice = get_color_wall_choice()
                if color_choice not in ["0", "1", "2", "3", "4",
                                        "5", "6", "7"]:
                    render_maze(maze, entry, exit, path, show_path,
                                color, color_pattern)
                    print("Error: Invalid choice. "
                          "Please choose between 0 and 7.")
                    continue

                if color_choice == "0":
                    render_maze(maze, entry, exit, path, show_path,
                                color, color_pattern)
                    continue
                color = choose_color(color_choice, color, "Default")
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
            elif menu_choice == "2":
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
                color_choice = get_color_pattern_choice()
                if color_choice not in ["0", "1", "2", "3", "4",
                                        "5", "6", "7"]:
                    render_maze(maze, entry, exit, path, show_path,
                                color, color_pattern)
                    print("Error: Invalid choice. "
                          "Please choose between 0 and 7.")
                    continue
                if color_choice == "0":
                    render_maze(maze, entry, exit, path, show_path,
                                color, color_pattern)
                    continue
                color_pattern = choose_color(color_choice,
                                             color_pattern, "Magenta")
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
            elif menu_choice == "0":
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
                continue
        elif choice == "4":
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram terminated by user.")
