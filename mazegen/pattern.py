"""Position the 42 pattern inside the maze border."""


def get_reserved_cells(width: int, height: int) -> set[tuple[int, int]]:
    """Return centered pattern coordinates when the grid has room."""
    if width < 9 or height < 7:
        return set()

    pattern = (
        "#...###",
        "#.....#",
        "###.###",
        "..#.#..",
        "..#.###",
    )

    left = (width - 7) // 2
    top = (height - 5) // 2

    reserved = {(left + x, top + y)
                for y, row in enumerate(pattern)
                for x, cell in enumerate(row) if cell == "#"}

    center = (width // 2, height // 2)

    if center in reserved:
        reserved = {(x + 1, y) for x, y in reserved}

    return reserved
