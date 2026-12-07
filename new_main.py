import random
from typing import Optional

# Constantes de bits para las paredes
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8
CLOSED = 15  # 0b1111


def create_grid(width: int, height: int) -> list[list[int]]:
    """Crea un grid bidimensional inicializado con todas las paredes cerradas."""
    # Usamos list comprehensions: más rápido y evita el cruce de x/y
    return [[CLOSED for _ in range(width)] for _ in range(height)]


def is_valid_cell(grid: list[list[int]], x: int, y: int) -> bool:
    """Verifica si las coordenadas (x, y) están dentro de los límites del mapa."""
    if not grid:
        return False
    height = len(grid)
    width = len(grid[0])
    return 0 <= x < width and 0 <= y < height


def remove_wall(grid: list[list[int]], x: int, y: int, direction: int) -> None:
    """Abre la pared en la dirección especificada usando operaciones de bits."""
    if is_valid_cell(grid, x, y):
        grid[y][x] &= ~direction


def connect_cells(grid: list[list[int]], x1: int, y1: int, x2: int, y2: int) -> None:
    """Conecta dos celdas adyacentes calculando automáticamente la dirección."""
    if not is_valid_cell(grid, x1, y1) or not is_valid_cell(grid, x2, y2):
        print(f"Invalid connection: [{x1}, {y1}] and [{x2}, {y2}]")
        return

    dx = x2 - x1
    dy = y2 - y1

    if dx == 1 and dy == 0:
        remove_wall(grid, x1, y1, EAST)
        remove_wall(grid, x2, y2, WEST)
    elif dx == -1 and dy == 0:
        remove_wall(grid, x1, y1, WEST)
        remove_wall(grid, x2, y2, EAST)
    elif dx == 0 and dy == 1:
        remove_wall(grid, x1, y1, SOUTH)
        remove_wall(grid, x2, y2, NORTH)
    elif dx == 0 and dy == -1:
        remove_wall(grid, x1, y1, NORTH)
        remove_wall(grid, x2, y2, SOUTH)
    else:
        print(f"Cells [{x1}, {y1}] and [{x2}, {y2}] are not adjacent.")


def get_neighbors(grid: list[list[int]], x: int, y: int) -> list[tuple[int, int]]:
    """Devuelve una lista de coordenadas de los vecinos válidos (dentro del grid)."""
    if not is_valid_cell(grid, x, y):
        return []

    neighbors = []
    # (dx, dy) para Norte, Este, Sur, Oeste
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if is_valid_cell(grid, nx, ny):
            neighbors.append((nx, ny))

    return neighbors


def choose_neighbor(neighbors: list[tuple[int, int]]) -> Optional[tuple[int, int]]:
    """Elige un vecino al azar, protegiendo contra listas vacías."""
    if not neighbors:
        return None
    return random.choice(neighbors)


def main() -> None:
    """Función principal de pruebas."""
    grid = create_grid(3, 3)

    print("Estado inicial (todo a 15):")
    for row in grid:
        print(row)

    print("\nAbriendo muros...")
    # Ahora puedes conectar en cualquier dirección con una sola función
    connect_cells(grid, 1, 1, 2, 1)  # Derecha
    connect_cells(grid, 2, 1, 2, 2)  # Abajo
    
    for row in grid:
        print(row)

    print("\nObteniendo vecinos de (0,0):")
    print(get_neighbors(grid, 0, 0))

    print("\nEligiendo un vecino al azar para (0,0):")
    rndm = choose_neighbor(get_neighbors(grid, 0, 0))
    print(rndm)


# Buena práctica en Python: evita que el código se ejecute si se importa desde otro archivo
if __name__ == "__main__":
    main()