import pyxel

SCREEN_WIDTH = 160
SCREEN_HEIGHT = 120
TITLE = "Conway's Game of Life"
FPS = 60
ALIVE = 7


def count_neighbours(grid, x: int, y: int) -> int:
    return sum(
        grid[(y + dy) % SCREEN_HEIGHT][(x + dx) % SCREEN_WIDTH] == ALIVE
        for dy in (-1, 0, 1)
        for dx in (-1, 0, 1)
        if (dx, dy) != (0, 0)
    )


def next_state(cell, n):
    if cell:
        return ALIVE if n in (2, 3) else 0
    return ALIVE if n == 3 else 0


def step(grid):
    return [
        [
            next_state(grid[y][x], count_neighbours(grid, x, y))
            for x in range(SCREEN_WIDTH)
        ]
        for y in range(SCREEN_HEIGHT)
    ]


def starting_grid():
    grid = [[0] * SCREEN_WIDTH for _ in range(SCREEN_HEIGHT)]
    for x, y in [
        (80, 60),
        (81, 60),
        (80, 61),
        (81, 61),  # block
        (1, 2),
        (1, 3),
        (1, 4),  # blinker
    ]:
        grid[y][x] = ALIVE
    return grid


class App:
    def __init__(self):
        pyxel.init(SCREEN_WIDTH, SCREEN_HEIGHT, TITLE, FPS)
        self.grid = starting_grid()
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btnp(pyxel.KEY_SPACE):
            self.grid = step(self.grid)

    def draw(self):
        pyxel.cls(0)
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell:
                    pyxel.pset(x, y, cell)


App()
