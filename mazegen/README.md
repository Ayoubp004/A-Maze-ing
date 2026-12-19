# mazegen

Generate and solve mazes with Python 3.10 or later. No runtime dependencies are required.

```python
import mazegen
from mazegen import MazeGenerator

print(mazegen.__file__)
maze = MazeGenerator(15, 11, seed=42)
maze.generate(True)
path = maze.solve((0, 0), (14, 10))
print(maze.to_hex())
print(maze.path_to_directions(path))
```

The first two arguments set width and height. Coordinates are zero-based
`(x, y)` pairs. Use the same seed to reproduce a maze. Read the wall masks
through `maze.grid[y][x]` or print them with `to_hex()`. The solver returns
a shortest path including both endpoints. Change `True` to `False` to
generate a maze with at least two independent cycles. A 2×2 grid only
supports perfect mode. Choose distinct endpoints outside the closed 42 pattern.
