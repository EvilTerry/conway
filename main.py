import pyxel

SCREEN_WIDTH = 160
SCREEN_HEIGHT = 120
TITLE = "Conway's Game of Life"
FPS = 60
ALIVE_COLOR = 7
grid = [[0 for i in range(SCREEN_WIDTH)] for j in range(SCREEN_HEIGHT)]


def get_adjacent_cells(grid, x: int, y: int) -> int:
    return sum(
        grid[(y + dy) % SCREEN_HEIGHT][(x + dx) % SCREEN_WIDTH] == ALIVE_COLOR
        for dy in (-1, 0, 1)
        for dx in (-1, 0, 1)
        if (dx, dy) != (0, 0)
    )


def starting_locations():
    # Cube in the middle
    grid[60][80] = ALIVE_COLOR
    grid[60][81] = ALIVE_COLOR
    grid[61][80] = ALIVE_COLOR
    grid[61][81] = ALIVE_COLOR

    # Single row
    grid[2][1] = ALIVE_COLOR
    grid[2][2] = ALIVE_COLOR
    grid[2][3] = ALIVE_COLOR


class App:
    def __init__(self):
        pyxel.init(SCREEN_WIDTH, SCREEN_HEIGHT, TITLE, FPS)
        starting_locations()
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btnp(pyxel.KEY_SPACE):
            new_grid = [row[:] for row in grid]
            for y in range(SCREEN_HEIGHT):
                for x in range(SCREEN_WIDTH):
                    alive = get_adjacent_cells(grid, x, y)

                    if grid[y][x] == 0:
                        if alive == 3:
                            new_grid[y][x] = ALIVE_COLOR
                    else:
                        if alive < 2:
                            new_grid[y][x] = 0
                        elif alive < 4:
                            new_grid[y][x] = ALIVE_COLOR
                        else:
                            new_grid[y][x] = 0

            for y in range(SCREEN_HEIGHT):
                grid[y] = new_grid[y][:]

    def draw(self):
        for y in range(SCREEN_HEIGHT):
            for x in range(SCREEN_WIDTH):
                pyxel.rect(x, y, 1, 1, grid[y][x])


App()
