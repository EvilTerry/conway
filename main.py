import time

import pyxel

SCREEN_WIDTH = 160
SCREEN_HEIGHT = 120
TITLE = "Conway's Game of Life"
FPS = 60
ALIVE = 7
DISPLAY_SCALE = 6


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
        (4, 4),
        (5, 5),
        (6, 5),
        (4, 6),
        (5, 6),  # glider
    ]:
        grid[y][x] = ALIVE
    return grid


class App:
    def __init__(self):
        pyxel.init(
            SCREEN_WIDTH,
            SCREEN_HEIGHT,
            title=TITLE,
            fps=FPS,
            display_scale=DISPLAY_SCALE,
        )
        pyxel.mouse(True)
        self.grid = starting_grid()
        self.running = False
        self.speed = 4  # How many times logic is run a second
        self.timer = 0.0
        self.last_time = time.perf_counter()
        pyxel.run(self.update, self.draw)

    def update(self):
        interval = 1.0 / self.speed
        now = time.perf_counter()
        self.timer += now - self.last_time
        self.last_time = now

        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btnp(pyxel.KEY_SPACE):
            self.running = not self.running

        if pyxel.btnp(pyxel.KEY_UP, hold=15, repeat=5) and self.speed < FPS:
            self.speed += 1

        if pyxel.btnp(pyxel.KEY_DOWN, hold=15, repeat=5) and self.speed > 1:
            self.speed -= 1

        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT, hold=15, repeat=1):
            self.grid[pyxel.mouse_y][pyxel.mouse_x] = ALIVE

        if pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT, hold=15, repeat=1):
            self.grid[pyxel.mouse_y][pyxel.mouse_x] = 0

        while self.timer >= interval:
            self.timer -= interval
            if self.running:
                self.grid = step(self.grid)

    def draw(self):
        pyxel.cls(0)
        pyxel.text(0, 0, str(self.speed), 1)
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell:
                    pyxel.pset(x, y, cell)


App()
