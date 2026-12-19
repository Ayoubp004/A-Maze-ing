*This project has been created as part of the 42 curriculum by efresnil, abenich.*

# A-Maze-ing

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Algorithms](https://img.shields.io/badge/Algorithms-DFS%20%7C%20BFS-orange)
![Package](https://img.shields.io/badge/Package-mazegen-purple)

## Table of Contents

- [Description](#description)
- [Features](#features)
- [Instructions](#instructions)
- [Configuration File](#configuration-file)
- [Interactive Menu](#interactive-menu)
- [Project Structure](#project-structure)
- [Maze Representation](#maze-representation)
- [Maze Generation](#maze-generation)
- [Maze Solving](#maze-solving)
- [The 42 Pattern](#the-42-pattern)
- [Output File Format](#output-file-format)
- [Maze Validation](#maze-validation)
- [Reusable Python Package](#reusable-python-package)
- [Technical Concepts and Defence Preparation](#technical-concepts-and-defence-preparation)
- [Testing](#testing)
- [Team and Project Management](#team-and-project-management)
- [Resources](#resources)
- [AI Usage](#ai-usage)
- [License](#license)

---

## Description

A-Maze-ing is a Python project developed as part of the 42 curriculum.

Its objective is to generate, solve, validate, and visualize randomly generated mazes using graph traversal algorithms, bitwise operations, object-oriented programming, and reusable software architecture.

The program reads a configuration file, generates a maze according to the provided parameters, calculates the shortest path between the entry and exit, and displays the result in an interactive terminal interface.

The maze generation engine is also distributed as an independent Python package called `mazegen`, allowing other developers to reuse it in their own projects.

---

## Features

- Random maze generation.
- Perfect and non-perfect maze modes.
- Randomized Depth-First Search generation.
- Breadth-First Search shortest path calculation.
- Reproducible generation using a seed.
- Bitwise wall representation.
- Visible 42 pattern inside the maze.
- Interactive terminal visualization.
- Maze regeneration without restarting the program.
- Show or hide the shortest path.
- Customizable wall and pattern colors.
- Hexadecimal output file generation.
- Configuration validation.
- Exception handling.
- Reusable Python package.
- Python type annotations and docstrings.
- Flake8 and Mypy static analysis.

---

## Instructions

### Requirements

- Python 3.10 or later.
- GNU Make.
- uv on your PATH.
- A terminal supporting Unicode characters and ANSI colors.

The application uses the Python Standard Library and does not require external runtime dependencies.

### Installation

Clone the repository:

```bash
git clone https://github.com/imlast999/a-maze-ing.git
cd a-maze-ing
```

From the repository root, run the following commands. No activation is needed.
`make install` creates or reuses `.venv` and installs the tools in
`requirements.txt` with uv. Python commands use `.venv/bin/python`.

```bash
make clean
make install
make lint
make lint-strict
make build
```

### Execution

Run the project using:

```bash
make
```

Or:

```bash
make run
```

The program can also be executed directly:

```bash
.venv/bin/python a_maze_ing.py config.txt
```

To use another configuration file:

```bash
.venv/bin/python a_maze_ing.py custom_config.txt
```

Alternatively:

```bash
make run CONFIG=custom_config.txt
```

### Makefile Commands

| Command | Description |
|---|---|
| `make` | Run the application |
| `make install` | Install development dependencies |
| `make build` | Build the mazegen wheel in the repository root |
| `make run` | Generate and display a maze |
| `make debug` | Run the application using PDB |
| `make clean` | Remove temporary files and caches |
| `make lint` | Run Flake8 and Mypy |
| `make lint-strict` | Run Flake8 and strict Mypy checks |

---

## Configuration File

The configuration file controls the maze generation process.

Each parameter follows the `KEY=VALUE` format.

### Example

```ini
# Maze configuration

WIDTH=15
HEIGHT=11
ENTRY=0,0
EXIT=14,10
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
```

### Configuration Parameters

| Parameter | Type | Required | Description |
|---|---|---|---|
| WIDTH | Integer | Yes | Number of columns |
| HEIGHT | Integer | Yes | Number of rows |
| ENTRY | Coordinate | Yes | Entry position |
| EXIT | Coordinate | Yes | Exit position |
| OUTPUT_FILE | String | Yes | Generated output filename |
| PERFECT | Boolean | Yes | Selects perfect or non-perfect generation |
| SEED | Integer | No | Controls reproducibility |

### Coordinate System

Coordinates are represented as `(x, y)`.

- `x` represents the column.
- `y` represents the row.
- `(0, 0)` represents the top-left cell.

```text
          X axis
        0   1   2   3
      +---+---+---+---+
    0 |   |   |   |   |
      +---+---+---+---+
Y   1 |   |   |   |   |
    2 |   |   |   |   |
      +---+---+---+---+
```

The corresponding cell is accessed using:

```python
grid[y][x]
```

### Configuration Validation

The configuration parser checks:

- Missing required parameters.
- Unknown parameters.
- Duplicate parameters.
- Invalid configuration lines.
- Invalid integer values.
- Invalid Boolean values.
- Non-positive dimensions.
- Invalid coordinate formats.
- Coordinates outside maze boundaries.
- Identical entry and exit positions.

The maze solver additionally rejects entry and exit positions located inside the reserved 42 pattern.

Empty lines and lines beginning with `#` are ignored.

### Perfect Mode

```ini
PERFECT=True
```

Generates a connected maze without cycles.

There is exactly one path between any two accessible cells.

### Non-Perfect Mode

```ini
PERFECT=False
```

Generates a maze containing multiple routes and cycles.

The algorithm attempts to reduce dead ends while preventing large open areas.

### Seed

```ini
SEED=42
```

A seed initializes the pseudo-random number generator.

Using the same seed, dimensions, generation mode, and implementation allows the same maze to be reproduced under the same runtime conditions.

When no seed is provided, generation uses the current random generator state.

---

## Interactive Menu

After generating the maze, the application displays the following menu:

```text
1. Re-generate a new maze
2. Show/Hide shortest path
3. Change maze colors
4. Quit
```

### Maze Symbols

| Symbol | Meaning |
|---|---|
| E | Entry |
| X | Exit |
| ■ | Shortest path |
| ███ | Fully closed cell |
| ━ | Horizontal wall |
| ┃ | Vertical wall |
| ╋ | Wall intersection |

### Regeneration

The user can generate a new maze without restarting the application.

The new maze is solved, displayed, and written to the output file.

The fixed seed is disabled during interactive regeneration to allow different results.

### Color Customization

The application allows independent customization of:

- Maze wall colors.
- The 42 pattern color.

Available colors include red, green, yellow, blue, magenta, cyan, and default colors.

The visualization uses ANSI escape sequences supported by compatible terminals.

---

## Project Structure

```text
a-maze-ing/
├── a_maze_ing.py
├── config.txt
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── display.py
│   ├── menu.py
│   ├── output.py
│   └── validator.py
├── mazegen/
│   ├── __init__.py
│   ├── README.md
│   ├── exporter.py
│   ├── generator.py
│   ├── neighbors.py
│   ├── pattern.py
│   ├── solver.py
│   └── validator.py
├── mazegen-1.0.0-py3-none-any.whl
├── requirements.txt
├── pyproject.toml
├── Makefile
├── LICENSE.md
├── README.md
└── .gitignore
```

### File Responsibilities

| File | Responsibility |
|---|---|
| a_maze_ing.py | Application entry point and orchestration |
| src/config.py | Configuration parsing and validation |
| config.txt | Default configuration |
| src/display.py | Terminal maze visualization |
| src/menu.py | Interactive menus and color selection |
| src/output.py | Output file generation |
| src/validator.py | Maze validation utilities |
| mazegen/generator.py | DFS generation and public MazeGenerator methods |
| mazegen/neighbors.py | Grid, walls and neighboring cells |
| mazegen/pattern.py | Centered 42 pattern |
| mazegen/solver.py | BFS shortest paths |
| mazegen/validator.py | Cycle, dead-end and open-area checks |
| mazegen/exporter.py | Hexadecimal walls and path directions |
| mazegen/__init__.py | Public package interface |
| pyproject.toml | Package metadata and build configuration |
| Makefile | Development task automation |
| LICENSE.md | Software license |

The generated `maze.txt` file is a runtime output rather than a source file.

### Application Architecture

```text
              config.txt
                   |
                   v
             src/config.py
                   |
                   v
             a_maze_ing.py
                   |
                   v
             MazeGenerator
             /           \
            /             \
     DFS Generation     BFS Solver
            \             /
             \           /
                   |
          +--------+--------+
          |                 |
          v                 v
    src/display.py     src/output.py
          |                 |
          v                 v
      src/menu.py          maze.txt
```

This separation of responsibilities makes the project easier to maintain, test, understand, and reuse.

---

## Maze Representation

### Two-Dimensional Grid

The maze is represented as a two-dimensional list of integers.

```python
grid: list[list[int]]
```

Each integer represents the walls of a single cell.

Instead of storing four separate Boolean values, the project uses four bits.

### Wall Representation

| Direction | Decimal | Binary | Hexadecimal |
|---|---:|---|---|
| North | 1 | 0001 | 1 |
| East | 2 | 0010 | 2 |
| South | 4 | 0100 | 4 |
| West | 8 | 1000 | 8 |

```text
             NORTH (1)
          +-----------+
          |           |
 WEST (8) |   CELL    | EAST (2)
          |           |
          +-----------+
             SOUTH (4)
```

A bit set to `1` means that the corresponding wall exists.

A bit set to `0` means that the corresponding wall is open.

### Cell Examples

| Decimal | Binary | Hex | Existing walls |
|---:|---|---|---|
| 0 | 0000 | 0 | None |
| 1 | 0001 | 1 | North |
| 3 | 0011 | 3 | North, East |
| 5 | 0101 | 5 | North, South |
| 10 | 1010 | A | East, West |
| 12 | 1100 | C | South, West |
| 15 | 1111 | F | All walls |

A newly initialized cell contains all four walls:

```text
1 + 2 + 4 + 8 = 15
```

### Bitwise Operations

#### AND — Checking a Wall

```python
cell & direction
```

Used to determine whether a particular wall exists.

Example:

```text
Cell:   1111
North:  0001
        ----
Result: 0001
```

The result is non-zero, so the north wall exists.

#### OR — Adding a Wall

```python
cell | direction
```

Example:

```text
Cell:   0101
East:   0010
        ----
Result: 0111
```

The east wall has been added.

#### AND NOT — Removing a Wall

```python
cell & ~direction
```

Example using the relevant four bits:

```text
Cell:       1111
NOT East:   1101
            ----
Result:     1101
```

The east wall has been removed.

#### Compound Assignment

```python
cell |= direction
cell &= ~direction
```

These operations modify the existing cell value.

### Wall Consistency

When two neighboring cells are connected, both corresponding walls must be removed.

```text
Before:

+---+---+
| A | B |
+---+---+

After:

+---+---+
| A   B |
+---+---+
```

If B is east of A:

- Remove the east wall of A.
- Remove the west wall of B.

The opposite direction mapping is:

| Direction | Opposite |
|---|---|
| North | South |
| East | West |
| South | North |
| West | East |

Removing only one wall would create an inconsistent maze.

---

## Maze Generation

### Depth-First Search (DFS)

The project uses randomized Depth-First Search with iterative backtracking.

DFS explores one branch as deeply as possible before returning to explore another branch.

The maze is initially filled with closed cells.

### Generation Steps

1. Initialize all cells with four walls.
2. Reserve the cells forming the 42 pattern.
3. Select a random accessible starting cell.
4. Mark the starting cell as visited.
5. Find unvisited neighboring cells.
6. Randomly select an unvisited neighbor.
7. Remove the walls between the current cell and its neighbor.
8. Push the current cell onto the stack.
9. Mark the neighbor as visited.
10. Move to the selected neighbor.
11. Backtrack when no unvisited neighbors remain.
12. Continue until all accessible cells have been visited.

### DFS Pseudocode

```text
initialize maze
choose starting cell
mark starting cell as visited

while unvisited cells remain:

    find unvisited neighbors

    if an unvisited neighbor exists:

        push current cell onto stack
        connect current cell to neighbor
        mark neighbor as visited
        move to neighbor

    otherwise:

        backtrack using the stack
```

### DFS Visualization

```text
Step 1: Start

S . .
. . .
. . .

Step 2: Explore a branch

S → A .
    ↓
.   B .
.   . .

Step 3: Continue exploring

S → A .
    ↓
.   B → C
        ↓
.   .   D
```

When the algorithm reaches a cell without unvisited neighbors, it backtracks.

### Stack — LIFO

DFS uses a stack to remember previous cells.

LIFO means Last In, First Out.

```text
Push A
Push B
Push C

Top
+---+
| C |
+---+
| B |
+---+
| A |
+---+

Pop -> C
Pop -> B
Pop -> A
```

Python lists provide the required operations:

```python
stack.append(cell)
stack.pop()
```

An explicit stack avoids relying on recursive function calls and reduces the risk of exceeding Python's recursion limit.

### Visited Set

The visited set records cells that have already been processed.

```python
visited: set[tuple[int, int]]
```

A set provides average constant-time membership checking.

It also prevents the generation algorithm from reconnecting already visited cells during perfect maze generation.

### Why DFS Was Chosen

DFS was selected because:

- It is relatively simple to implement and understand.
- It naturally generates a spanning tree.
- It produces connected mazes without cycles.
- It works efficiently on rectangular grids.
- It produces long, winding corridors.
- It can be implemented iteratively using a stack.
- Random neighbor selection introduces variety.

### Alternative Algorithms

| Algorithm | Main characteristic |
|---|---|
| DFS | Long corridors and deep exploration |
| Prim's | Expands a growing tree from its frontier |
| Kruskal's | Connects separate components while avoiding cycles |
| Wilson's | Generates uniform spanning trees using loop-erased random walks |

DFS was chosen as the generation algorithm implemented in this project.

---

## Perfect and Non-Perfect Mazes

### Graph Theory

A maze can be represented as an undirected graph.

- Vertex: an accessible cell.
- Edge: an open passage between neighboring cells.
- Path: a sequence of connected vertices.
- Cycle: a closed route through the graph.
- Degree: number of open passages connected to a cell.

The fully closed cells forming the 42 pattern are excluded from the accessible graph.

### Perfect Maze

A perfect maze is connected and acyclic.

```text
A --- B --- C
      |
      D --- E
```

For a connected perfect maze:

```text
Edges = Vertices - 1
```

There is exactly one simple path between any two accessible vertices.

### Non-Perfect Maze

A non-perfect maze contains cycles.

```text
A --- B
|     |
D --- C
```

Multiple paths may exist between two cells.

The project first generates a perfect maze and then attempts to add additional connections.

### Independent Cycle Calculation

For a connected undirected graph:

```text
Cycles = Edges - Vertices + 1
```

Example:

```text
Vertices = 100
Edges    = 105

Cycles = 105 - 100 + 1
Cycles = 6
```

This formula calculates the number of independent cycles, not the total number of possible closed paths.

For a graph with multiple connected components, the general formula is:

```text
Cycles = Edges - Vertices + Components
```

### Cycle Creation

Additional connections are created by opening walls between accessible neighboring cells that are not already connected.

Each new edge added to a connected graph increases its independent cycle count by one.

The implementation verifies that the generated non-perfect maze contains at least two independent cycles.

### Dead Ends

A dead end is an accessible cell with exactly one open passage.

```text
+---+---+---+
|       | D |
+---+   +   +
    |       |
    +-------+
```

A cell with degree one is a dead end.

The non-perfect generation algorithm attempts to remove dead ends by opening additional valid connections.

Some dead ends may remain because of the maze geometry and the reserved 42 pattern.

### Large Open Areas

The algorithm checks for fully open 3 × 3 areas when adding connections.

```text
Invalid open area:

+-----------+
|           |
|           |
|           |
+-----------+
```

If a new connection creates a prohibited open area, the connection is reverted.

---

## Maze Solving

### Breadth-First Search (BFS)

The project uses Breadth-First Search to calculate the shortest path between the entry and exit.

BFS explores the graph level by level.

```text
Distance from entry:

0 1 2
1 2 3
2 3 4
```

The example illustrates BFS distances in an unobstructed grid.

In an actual maze, only accessible neighbors can be visited.

### Why BFS Was Chosen

- It guarantees a shortest path in an unweighted graph.
- Every movement between neighboring cells has the same cost.
- It is simple to implement using a queue.
- It works with both perfect and non-perfect mazes.
- It avoids repeatedly exploring visited cells.

DFS can find a path, but it does not generally guarantee the shortest path when multiple routes exist.

### Queue — FIFO

BFS uses a queue.

FIFO means First In, First Out.

```text
Enqueue A
Enqueue B
Enqueue C

Front             Back
  A  ----  B  ----  C

Dequeue -> A
Dequeue -> B
Dequeue -> C
```

The project uses:

```python
from collections import deque
```

The main operations are:

```python
queue.append(cell)
queue.popleft()
```

A deque provides efficient removal from the beginning of the queue.

Using `list.pop(0)` would require shifting the remaining elements.

### Parent Dictionary

The parent dictionary records the cell from which another cell was discovered.

```python
parents: dict[tuple[int, int], tuple[int, int]]
```

Example:

```text
Entry -> A -> B -> Exit

parents[A]    = Entry
parents[B]    = A
parents[Exit] = B
```

### Path Reconstruction

After finding the exit, the algorithm follows the parent dictionary backward:

```text
Exit -> B -> A -> Entry
```

The resulting list is reversed:

```text
Entry -> A -> B -> Exit
```

This produces the shortest path in the correct order.

### BFS Pseudocode

```text
add entry to queue
mark entry as visited

while queue is not empty:

    remove first cell from queue

    if current cell is exit:
        stop searching

    for each accessible neighbor:

        if neighbor has not been visited:

            record its parent
            mark it as visited
            add it to queue

reconstruct path from exit to entry
reverse path
```

### DFS vs BFS

| Property | DFS | BFS |
|---|---|---|
| Data structure | Stack | Queue |
| Processing order | LIFO | FIFO |
| Exploration | Depth first | Level by level |
| Shortest path guarantee | No, in general | Yes, for unweighted graphs |
| Project usage | Maze generation | Maze solving |
| Time complexity | O(V + E) | O(V + E) |

### Complexity

For a maze with width W and height H:

```text
V ≤ W × H
```

Each cell has at most four neighbors.

Therefore, the number of edges is proportional to the number of cells.

The core DFS generation and BFS solving algorithms have:

```text
Time complexity:  O(W × H)
Space complexity: O(W × H)
```

The non-perfect generation stage performs additional connection attempts, dead-end processing, and open-area checks.

Its total cost can be higher than the core DFS traversal because some validation operations scan the entire grid.

---

## The 42 Pattern

The maze contains a visible 42 pattern represented by fully closed cells.

```text
█   ███
█     █
███ ███
  █ █
  █ ███
```

These cells have the value:

```text
Binary:      1111
Decimal:     15
Hexadecimal: F
```

The pattern is centered within the maze.

### Reserved Cells

The reserved cells are stored in a set of coordinates.

They are marked as visited during maze initialization so that DFS does not carve passages through them.

Additional connections also exclude reserved cells.

The entry and exit cannot be located inside the pattern.

### Small Mazes

The current implementation requires a minimum width of 9 and height of 7 to display its centered pattern with surrounding space.

If the maze is too small, a warning is generated and the pattern is omitted.

The maze can still be generated if its remaining configuration is valid.

---

## Output File Format

The maze is exported to a text file using hexadecimal notation.

Each hexadecimal character represents the four wall bits of one cell.

### File Structure

```text
<maze row 1>
<maze row 2>
...
<maze row H>

<entry x>,<entry y>
<exit x>,<exit y>
<shortest path directions>
```

### Example

```text
955395513953D53
AD3AC53AAABC552
C3AC53AAC6C397A
BA83FAAAFFFA856
AC6AFC6857FAE93
C396FFFAFFFA96A
96A93BFAFD546BA
83AAC6FAFFFD52A
EAAC3954579156A
96C3AC55396C53A
C5544557C4557C6

0,0
14,10
EEESSEESSENNNWWNEEESSSSSSSSWWSEEESENENESEESE
```

### Direction Encoding

| Character | Movement |
|---|---|
| N | North |
| E | East |
| S | South |
| W | West |

The path is converted from a list of coordinates into a string of movement directions.

Example:

```text
Coordinates:

(0,0) -> (1,0) -> (1,1) -> (2,1)

Directions:

ESE
```

### Why Hexadecimal?

A maze cell uses four bits.

Four bits can represent sixteen different values:

```text
2^4 = 16
```

A single hexadecimal character represents exactly four bits.

Therefore, hexadecimal notation provides a compact representation of every possible wall combination.

---

## Maze Validation

The project includes validation utilities in `src/validator.py`.

These utilities are intended to help verify generated mazes during development and testing.

### Connectivity

Every accessible cell should be reachable from the entry.

The validation traverses the maze and compares the number of reachable cells with the expected number of accessible cells.

```text
Accessible cells = Width × Height - Reserved cells
```

### Wall Consistency

Adjacent cells must agree about their shared wall.

For example, the east wall of one cell must match the west wall of its eastern neighbor.

### External Borders

The outer walls of the maze must remain closed.

The entry and exit are designated internal cells rather than openings in the external borders.

### Reserved Cells

All reserved 42 pattern cells must remain fully closed.

```text
Cell value = 15
```

### Corners and Center

The validation utilities check whether the four corners and the center have accessible passages.

This is particularly relevant to the non-perfect maze requirements.

### Cycle Validation

A perfect maze must have zero independent cycles.

A non-perfect maze must contain at least two independent cycles.

### Open Area Validation

The generator checks for prohibited fully open 3 × 3 areas.

### Dead-End Validation

The generator can identify accessible cells with exactly one open passage.

The non-perfect generation process attempts to reduce their number.

The validation utilities are separate from the main application and are not automatically executed as a complete validation suite during every normal run.

---

## Reusable Python Package

The maze generation engine is implemented as an independent class:

```python
MazeGenerator
```

It is distributed through the `mazegen` package.

The package does not depend on the configuration parser, terminal display, interactive menu, or output module.

### Package Structure

```text
mazegen/
├── __init__.py
├── README.md
├── exporter.py
├── generator.py
├── neighbors.py
├── pattern.py
├── solver.py
└── validator.py
```

### Installation

Build the wheel with `make build` after `make install`. For another project,
copy the wheel into its directory and run these commands there.

```bash
uv venv .venv
uv pip install --python .venv/bin/python ./mazegen-1.0.0-py3-none-any.whl
```

### Live coding example for the 42 evaluation

Save this as `demo.py` in that other project. Run `.venv/bin/python demo.py`.
The first line of output should point to `site-packages/mazegen/__init__.py`.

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

### Non-Perfect Maze Example

```python
from mazegen import MazeGenerator

maze = MazeGenerator(15, 11, seed=42)

maze.generate(perfect=False)

path = maze.solve((0, 0), (14, 10))

print(maze.count_cycles())
print(maze.get_dead_ends())
```

### Public API

| Method or attribute | Description |
|---|---|
| MazeGenerator(width, height, seed) | Create a maze generator |
| generate(perfect) | Generate a maze |
| solve(entry, exit) | Calculate the shortest path |
| to_hex() | Return the hexadecimal representation |
| path_to_directions(path) | Convert coordinates to directions |
| count_edges() | Count open connections |
| count_cycles() | Count independent cycles in a connected maze |
| get_dead_ends() | Return dead-end coordinates |
| has_open_area() | Check for prohibited open areas |
| grid | Access the generated maze structure |
| reserved | Access the reserved coordinates |

### Package Initialization

The `__init__.py` file defines the public package interface.

```python
from .generator import MazeGenerator

__all__ = ["MazeGenerator"]
```

This allows users to write:

```python
from mazegen import MazeGenerator
```

Instead of:

```python
from mazegen.generator import MazeGenerator
```

### Building the Package

The project uses `setuptools` as its build backend.

Build the wheel using:

```bash
make install
make build
```

Generated distribution:

```text
mazegen-1.0.0-py3-none-any.whl
```

### Wheel Filename

| Component | Meaning |
|---|---|
| mazegen | Package name |
| 1.0.0 | Package version |
| py3 | Python 3 compatibility tag |
| none | No specific binary ABI |
| any | Platform-independent wheel |
| whl | Wheel distribution format |

The package metadata additionally requires Python 3.10 or later.

### pyproject.toml

The `pyproject.toml` file defines:

- Build system.
- Build dependencies.
- Package name.
- Package version.
- Python version requirement.
- Authors.
- License.
- Runtime dependencies.
- Packages included in the distribution.

The application has no external runtime dependencies.

---

## Technical Concepts and Defence Preparation

### 1. Object-Oriented Programming

The project uses a class to group maze data and related operations.

#### Class

A class is a blueprint describing the attributes and methods of an object.

```python
MazeGenerator
```

#### Object

An object is an instance of a class.

```python
maze = MazeGenerator(15, 11, seed=42)
```

#### Constructor

The `__init__()` method initializes the object's attributes.

In this project, it initializes the dimensions, seed, grid, and reserved cells.

#### self

`self` represents the current object.

It allows methods to access and modify the state of that object.

#### Attributes

Attributes represent the state of an object.

Examples:

```text
self.width
self.height
self.seed
self.grid
self.reserved
```

#### Methods

Methods are functions associated with a class.

Examples:

```text
generate()
solve()
to_hex()
count_cycles()
```

#### Encapsulation

Encapsulation groups related data and behavior inside a class.

The maze generator manages its grid and generation operations independently of the application's interface.

Python does not enforce private access for these public attributes.

#### Abstraction

Abstraction hides implementation complexity behind a simpler interface.

A developer can generate a maze by calling:

```python
maze.generate(True)
```

Without manually implementing DFS or wall manipulation.

Inheritance and polymorphism are not necessary for the current maze generator architecture.

### 2. Python Data Structures

| Structure | Project usage |
|---|---|
| list | Maze grid, DFS stack, shortest path |
| tuple | Cell coordinates |
| set | Visited cells and reserved cells |
| dict | Configuration and BFS parents |
| deque | BFS queue |

#### List

A mutable and ordered collection.

Used for the grid and the DFS stack.

#### Tuple

An immutable and ordered collection.

Used for coordinates:

```python
(4, 3)
```

Tuples containing integers are hashable and can be stored in sets or used as dictionary keys.

#### Set

An unordered collection of unique hashable elements.

Used to avoid duplicate visits and efficiently check whether cells have already been visited.

#### Dictionary

Stores key-value pairs.

Used for configuration parameters and BFS parent relationships.

#### Deque

A double-ended queue.

Supports efficient insertion and removal at both ends.

### 3. Mutability

Mutable objects can be modified after creation.

Examples:

- Lists.
- Dictionaries.
- Sets.

Immutable objects cannot be modified in place.

Examples:

- Integers.
- Strings.
- Tuples.

The maze grid must be mutable because its wall values change during generation.

Coordinates are represented by immutable tuples because they are used as dictionary keys and set elements.

### 4. Randomness and Seeds

Python's `random` module provides pseudo-random number generation.

```python
random.seed(42)
```

A seed initializes the generator's internal state.

The generated values appear random but follow a deterministic sequence when the same state and operations are reproduced.

The current implementation uses the global random generator.

An independent `random.Random` instance could improve isolation between different maze objects.

### 5. Graph Theory

Important definitions:

- Vertex: a cell.
- Edge: a passage.
- Adjacent vertices: directly connected cells.
- Connected graph: all accessible vertices are reachable.
- Tree: a connected graph without cycles.
- Spanning tree: a tree containing all vertices of a graph.
- Cycle: a closed route.
- Degree: number of edges connected to a vertex.

A perfect maze is a spanning tree of the accessible cell graph.

### 6. Bitwise Operators

| Operator | Meaning |
|---|---|
| `&` | Bitwise AND |
| `\|` | Bitwise OR |
| `^` | Bitwise XOR |
| `~` | Bitwise NOT |
| `<<` | Left shift |
| `>>` | Right shift |

The project primarily uses AND, OR, and NOT to manage cell walls.

Bitwise operations manipulate individual bits rather than treating integers only as numerical quantities.

### 7. Type Hints

Type hints describe the expected types of variables, parameters, and return values.

Examples:

```python
width: int
seed: int | None
path: list[tuple[int, int]]
```

`int | None` means that the value can be either an integer or `None`.

Type hints improve readability and allow static analysis tools to detect potential type errors.

Python does not generally enforce type hints automatically at runtime.

### 8. Exception Handling

The project uses exception handling to manage invalid inputs and unexpected situations.

Important exceptions include:

| Exception | Example |
|---|---|
| ValueError | Invalid dimensions or coordinates |
| RuntimeError | Maze generation or solving failure |
| OSError | File access or writing failure |
| KeyboardInterrupt | User presses Ctrl+C |
| EOFError | Input stream is closed |

#### try and except

`try` contains operations that may fail.

`except` handles the corresponding exception.

#### raise

`raise` explicitly signals an error when an operation cannot continue correctly.

Example:

```python
raise ValueError("Invalid maze dimensions")
```

### 9. Context Managers

The project uses context managers for file operations.

```python
with open(filename, "r") as file:
    content = file.read()
```

The file is automatically closed when leaving the context, including when an exception occurs.

This helps prevent resource leaks.

### 10. File Modes

| Mode | Description |
|---|---|
| r | Read an existing file |
| w | Write or overwrite a file |
| a | Append to a file |

The configuration parser uses read mode.

The output module uses write mode.

### 11. Modules and Packages

A module is a Python file containing reusable code.

Examples:

```text
src/config.py
src/display.py
mazegen/generator.py
```

A package groups related modules.

Example:

```text
mazegen/
```

The `__init__.py` file initializes the regular package and defines its public interface.

### 12. Absolute and Relative Imports

Absolute import:

```python
from mazegen.generator import MazeGenerator
```

Relative import:

```python
from .generator import MazeGenerator
```

Relative imports refer to modules within the current package.

### 13. Application Entry Point

```python
if __name__ == "__main__":
    main()
```

When a Python file is executed directly, its `__name__` is set to `"__main__"`.

When it is imported, its name corresponds to its module name.

This condition prevents the main application from automatically running when the module is imported.

### 14. Command-Line Arguments

The `sys.argv` list contains the arguments passed to the program.

Example:

```bash
.venv/bin/python a_maze_ing.py config.txt
```

Produces:

```python
["a_maze_ing.py", "config.txt"]
```

The program checks that exactly one configuration filename has been provided.

### 15. Virtual Environments

A virtual environment isolates Python packages from the system Python installation.

```bash
make install
.venv/bin/python --version
```

Benefits:

- Dependency isolation.
- Avoiding conflicts between projects.
- Installing development tools without modifying system packages.
- Testing package installation.

### 16. uv, Setuptools and Build

| Tool | Responsibility |
|---|---|
| uv | Create environments and install packages |
| setuptools | Build and configure Python distributions |
| build | Invoke a package build backend |
| wheel | Distribution format |
| pyproject.toml | Package and build configuration |

A build dependency is required to build the package.

A runtime dependency is required to execute the installed package.

### 17. Makefile

A Makefile automates common development tasks.

#### Variables

```makefile
PYTHON := .venv/bin/python
MAIN = a_maze_ing.py
CONFIG = config.txt
```

Variables are expanded using:

```makefile
$(PYTHON)
```

#### Targets

A target defines a task.

```makefile
run:
	$(PYTHON) $(MAIN) $(CONFIG)
```

Recipe lines must begin with a tab.

#### .PHONY

```makefile
.PHONY: run install debug clean lint lint-strict build
```

Declares targets that represent actions rather than generated files.

#### .DEFAULT_GOAL

```makefile
.DEFAULT_GOAL := run
```

Specifies the target executed when `make` is called without arguments.

#### Generated directories

Both lint targets skip `.venv/`, `build/` and `dist/` so generated files do not duplicate source modules.

### 18. Flake8 and Mypy

Flake8 checks Python code style and detects several common programming mistakes.

Mypy performs static type checking.

```bash
make lint
make lint-strict
```

Strict mode enables additional type-checking restrictions.

Passing static analysis does not prove that the program is logically correct. Functional tests are also necessary.

### 19. Python Debugger

The project supports debugging using PDB.

```bash
make debug
```

Useful commands:

| Command | Description |
|---|---|
| n | Execute the next line |
| s | Step into a function |
| c | Continue execution |
| b | Set or list breakpoints |
| p | Print an expression |
| pp | Pretty-print an expression |
| l | Display nearby source lines |
| r | Continue until the function returns |
| q | Quit the debugger |

A breakpoint pauses execution at a selected location, allowing the developer to inspect program state.

### 20. Separation of Concerns

Each module has a specific responsibility.

For example:

- Configuration parsing is separated from generation.
- Generation is separated from visualization.
- Visualization is separated from output serialization.
- Validation utilities are separated from the main application.

This architecture improves maintainability and allows the maze engine to be reused independently.

### 21. ANSI Escape Sequences

ANSI escape sequences control terminal formatting.

They allow the application to change text colors without modifying the maze data.

A reset sequence restores the terminal's default formatting.

The visualization layer is therefore independent of the maze's internal representation.

---

## Defence Questions

### Why is each cell initialized to 15?

Because 15 is `1111` in binary, meaning all four walls are closed.

### Why are the direction values 1, 2, 4 and 8?

They are powers of two, so each direction occupies a different bit.

### Why must both neighboring walls be removed?

Because a passage must be consistent from both sides.

### Why use DFS for generation?

It efficiently visits all accessible cells and naturally creates a spanning tree when connections are made only to unvisited cells.

### Why use BFS for solving?

BFS guarantees a shortest path when all edges have equal cost.

### What is the difference between a stack and a queue?

A stack uses LIFO, while a queue uses FIFO.

### Why use a set for visited cells?

It prevents duplicate visits and provides average constant-time membership checking.

### Why use tuples for coordinates?

Tuples containing integers are immutable and hashable, making them suitable for sets and dictionary keys.

### How is a perfect maze different from a non-perfect maze?

A perfect maze has no cycles. A non-perfect maze contains cycles and may offer multiple routes.

### How do you calculate independent cycles?

For a connected graph:

```text
Edges - Vertices + 1
```

### How do you prevent counting an edge twice?

Count only open east and south connections when traversing the grid.

### How do you reconstruct the shortest path?

Follow the parent dictionary from the exit to the entry, then reverse the resulting list.

### How do you preserve the 42 pattern?

Reserve its coordinates, exclude them from carving, and keep all four walls closed.

### What happens if the maze is too small?

The program warns that the pattern cannot be displayed and omits it.

### Why use hexadecimal output?

One hexadecimal character represents exactly four bits, which correspond to the four walls.

### What does a seed do?

It initializes the pseudo-random generator and allows reproducible generation.

### Why use an explicit stack instead of recursion?

It avoids relying on Python's limited recursion depth.

### What is the purpose of `__init__.py`?

It initializes the package and exposes the public API.

### What is a wheel?

A built Python distribution that can be installed using pip.

### What is the purpose of `pyproject.toml`?

It defines package metadata, build configuration, dependencies, and distribution settings.

### Why is the maze engine reusable?

It does not depend on the application menu, configuration parser, or terminal renderer.

### Does Mypy guarantee that the program works?

No. Mypy checks types, not complete algorithmic correctness.

### What happens if the output file cannot be written?

The application handles the corresponding file operation error and reports it.

### What is the complexity of DFS and BFS?

Both have O(V + E) time complexity. For the core traversal of this rectangular maze, this simplifies to O(W × H).

### Does the non-perfect generation have exactly the same complexity?

Not necessarily. Additional connection attempts and full-grid validation scans introduce extra processing.

---

## Testing

The project has been tested through manual execution, validation utilities, package installation, and static analysis.

### Static Analysis

```bash
make lint
make lint-strict
```

Observed successful result:

```text
Success: no issues found in 8 source files
```

### Functional Testing

| Test | Observed result |
|---|---|
| Perfect maze generation | Passed |
| Non-perfect maze generation | Passed for tested configurations |
| Shortest path calculation | Passed |
| Seed reproducibility | Passed |
| Maze regeneration | Passed |
| Interactive menu | Passed |
| Color selection | Passed |
| Invalid configuration handling | Passed for tested inputs |
| Missing configuration file | Passed |
| Small maze generation | Passed for tested valid dimensions |
| Invalid entry position | Passed |
| Hexadecimal output generation | Passed |
| Wheel generation | Passed |
| External package import | Passed |
| Installed package generation and solving | Passed |
| License inclusion in final wheel | Passed |

### Additional Verification Checklist

Before submission, verify:

- Multiple maze dimensions.
- Multiple seeds.
- Both generation modes.
- Wall consistency.
- External borders.
- Complete connectivity.
- Reserved pattern integrity.
- Independent cycle count.
- Dead-end count.
- Absence of prohibited open areas.
- Correct output file structure.
- Invalid and inaccessible configuration files.
- Final wheel installation in a clean environment.

These checks are important because successful tests on selected configurations do not guarantee correctness for every possible maze.

### Package Isolation Test

From the repository root after building, reinstall the wheel and test the import outside the source tree.

```bash
uv pip install --python .venv/bin/python --reinstall ./mazegen-1.0.0-py3-none-any.whl
python_bin="$PWD/.venv/bin/python"
(cd "$(mktemp -d)" && "$python_bin" -I -c 'import mazegen; print(mazegen.__file__)')
```

The path should contain `site-packages/mazegen/__init__.py`.

---

## Team and Project Management

### Team Members

## Team Roles and Responsibilities

| Member | Responsibilities |
|---|---|
| `abenich` | Maze generation using randomized DFS, shortest-path solving using BFS, bitwise wall representation, cycle management, and maze validation. |
| `efresnil` | Configuration parsing, input validation, terminal visualization, interactive menu, color customization, output file generation, and Makefile development. |
| Both | Reusable `mazegen` package development, project architecture, debugging, functional testing, documentation, code review, integration, and subject compliance verification. |

Both team members collaborated throughout the project to ensure code quality, maintainability, and compliance with the subject requirements.

### Development Planning

The project was organized around the following technical milestones:

1. Configuration parsing.
2. Maze grid representation.
3. Bitwise wall manipulation.
4. DFS maze generation.
5. BFS maze solving.
6. Perfect and non-perfect maze generation.
7. Reserved 42 pattern.
8. Terminal visualization.
9. Interactive menu.
10. Output file generation.
11. Error handling and validation.
12. Type checking and documentation.
13. Python package distribution.
14. Makefile automation.
15. Final testing and documentation.

### Planning Evolution

Development progressed incrementally, with the core maze generation and solving functionality implemented before completing error handling, packaging, and development automation.

Testing helped identify issues related to maze connectivity, wall consistency, configuration validation, and package organization.

During integration, we separated the terminal application in `src/` from the reusable `mazegen` package. We then tested the wheel outside the repository to check that it worked without the application files.

### What Worked Well

- Incremental implementation.
- Separating generation from visualization.
- Using a reusable maze generation class.
- Testing generation and solving independently.
- Using reproducible seeds.
- Applying static analysis.
- Building and testing an independent Python package.

### Possible Improvements

- Expand automated unit testing.
- Test more combinations of dimensions and seeds.
- Improve dead-end removal.
- Use an independent random generator for each maze object.
- Optimize repeated open-area validation.
- Improve portability of terminal screen clearing.
- Support additional maze generation algorithms.
- Add graphical visualization or generation animation.

### Development Tools

| Tool | Purpose |
|---|---|
| Python | Main programming language |
| Git | Version control |
| GitHub | Repository hosting and collaboration |
| GNU Make | Task automation |
| Flake8 | Code style analysis |
| Mypy | Static type checking |
| PDB | Interactive debugging |
| uv | Package installation and virtual environments |
| Setuptools | Package build backend |
| Build | Python distribution generation |

---

## Resources

### Python Documentation

- [Python Documentation](https://docs.python.org/3/)
- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python Random Module](https://docs.python.org/3/library/random.html)
- [Python Collections and Deque](https://docs.python.org/3/library/collections.html)
- [Python Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python Modules and Packages](https://docs.python.org/3/tutorial/modules.html)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [Python Debugger](https://docs.python.org/3/library/pdb.html)
- [Python Virtual Environments](https://docs.python.org/3/library/venv.html)

### Algorithms and Graph Theory

- [Depth-First Search](https://en.wikipedia.org/wiki/Depth-first_search)
- [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Maze Generation Algorithms](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Spanning Trees](https://en.wikipedia.org/wiki/Spanning_tree)
- [Cycle Space](https://en.wikipedia.org/wiki/Cycle_space)
- [Bitwise Operations](https://en.wikipedia.org/wiki/Bitwise_operation)

### Development and Packaging

- [Python Packaging User Guide](https://packaging.python.org/)
- [Setuptools Documentation](https://setuptools.pypa.io/)
- [Python Build Documentation](https://build.pypa.io/)
- [Flake8 Documentation](https://flake8.pycqa.org/)
- [Mypy Documentation](https://mypy.readthedocs.io/)
- [GNU Make Manual](https://www.gnu.org/software/make/manual/)
- [PEP 8 — Python Style Guide](https://peps.python.org/pep-0008/)
- [PEP 257 — Docstring Conventions](https://peps.python.org/pep-0257/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 517 — Build System Interface](https://peps.python.org/pep-0517/)
- [PEP 639 — Package License Metadata](https://peps.python.org/pep-0639/)

---

## AI Usage

Artificial intelligence, particularly ChatGPT, was used as a learning and development assistant during the project.

AI assistance included:

- Explaining DFS and BFS algorithms.
- Explaining graph theory and maze properties.
- Understanding bitwise operations.
- Providing incremental implementation guidance.
- Reviewing Python functions and class organization.
- Identifying potential logical errors.
- Suggesting test cases and edge cases.
- Assisting with exception handling.
- Helping write and review docstrings.
- Explaining Python packaging and virtual environments.
- Assisting with the `pyproject.toml` configuration.
- Guiding Makefile implementation.
- Explaining static analysis and debugging tools.
- Drafting and organizing project documentation.
- Preparing technical questions for the defence.

AI-generated suggestions were reviewed through implementation discussions, manual execution, debugging, and static analysis.

The team remains responsible for understanding, verifying, and explaining the submitted code and documentation.

---

## License

This project is distributed under the MIT License.

Copyright (c) 2026 efresnil & abenich.

The license allows the software to be used, modified, and redistributed, provided that the copyright and license notices are preserved.

See [LICENSE.md](LICENSE.md) for the complete license.

---

**A-Maze-ing — 42 Curriculum**
