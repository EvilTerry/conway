import pyxel


class App:
    def __init__(self):
        pyxel.init(160, 120)
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

    def draw(self):
        pyxel.cls(0)
        for x in range(pyxel.width):
            for y in range(pyxel.height):
                if (x + y) % 2 == 1:
                    pyxel.rect(x, y, 1, 1, 7)


App()
