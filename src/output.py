from mazegen.generator import MazeGenerator


def write_output(file_name: str, maze: MazeGenerator,
                 entry: tuple[int, int],
                 exit: tuple[int, int],
                 path: list[tuple[int, int]]) -> None:
    """Write the maze, entry, exit and shortest path to a file."""
    with open(file_name, "w") as file:
        file.write(f"{maze.to_hex()}\n")
        file.write(f"{entry[0]},{entry[1]}\n")
        file.write(f"{exit[0]},{exit[1]}\n")
        file.write(f"{maze.path_to_directions(path)}\n")
