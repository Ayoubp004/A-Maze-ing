from mazegen.generator import MazeGenerator
from config import reading
from display import render_maze
from validator import validate_connectivity, validate_walls, validate_borders
from validator import validate_reserved_cells, validate_corners_and_center
from validator import count_edges, count_cycles
from output import write_output
import sys
from menu import get_choice, get_color_wall_choice, get_color_pattern_choice
from menu import choose_color, get_color_choice


def main() -> None:
    if len(sys.argv) < 2:
        print("No config file was choosen .")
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
    maze_type = config["PERFECT"] == "True"
    output = str(config["OUTPUT_FILE"])
    show_path = True
    positions: list[tuple[int, int]] = [entry, exit]
    maze = MazeGenerator(width, height, seed)

    try:
        for n in positions:
            if n in maze.reserved:
                raise ValueError(f"Error: {n} is inside the 42 pattern")
        maze.generate(maze_type)
    except ValueError as error:
        print(error)
        return
    except RuntimeError as error:
        print(error)
        return

    path = maze.solve(entry, exit)
    render_maze(maze, entry, exit, path, show_path)

    directions = maze.path_to_directions(path)
    print(directions)
    print(f"Directions length: {len(directions)}")
    print(f"Expected length: {len(path) - 1}")
    connectivity = validate_connectivity(maze, entry)
    walls = validate_walls(maze)
    borders = validate_borders(maze)
    reserved_cells = validate_reserved_cells(maze)
    corners_and_center = validate_corners_and_center(maze)
    edges = count_edges(maze)
    cycles = count_cycles(maze)
    print(f"Full connectivity: {connectivity}")
    print(f"Wall consistency: {walls}")
    print(f"External borders: {borders}")
    print(f"Reserved cells: {reserved_cells}")
    print(f"Corners and center: {corners_and_center}")
    print(f"Total edges: {edges}")
    print(f"Total cycles: {cycles}")
    print(f"Has open area: {maze.has_open_area()}")
    print(f"Total dead ends: {maze.get_dead_ends()}")
    print(f"Config seed: {seed}")
    print(f"Object seed: {maze.seed}")
    print(maze.to_hex())
    try:
        write_output(output, maze, entry, exit, path)
    except OSError as error:
        print(error)
        return
    show_path = True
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
                maze.generate(maze_type)
                path = maze.solve(entry, exit)
            except RuntimeError as error:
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
            menu_choice = get_color_choice()
            if menu_choice not in ["1", "2", "0"]:
                print("Error: Invalid choice. "
                      "Please choose between 0 and 2.")
                continue
            if menu_choice == "1":
                color_choice = get_color_wall_choice()
                if color_choice == "0":
                    continue
                color = choose_color(color_choice, color, "Default")
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
            elif menu_choice == "2":
                color_choice = get_color_pattern_choice()
                if color_choice == "0":
                    continue
                color_pattern = choose_color(color_choice,
                                             color_pattern, "Magenta")
                render_maze(maze, entry, exit, path, show_path,
                            color, color_pattern)
            elif menu_choice == "0":
                continue
        elif choice == "4":
            break


if __name__ == "__main__":
    main()
