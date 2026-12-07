

class MazeGenerator:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.grid = self.create_grid()
        self.reserved = self.get_reserved_cells()

