import raylib as rl


class Player:
    def __init__(self):
        self.position = rl.Rectangle(
            rl.GetScreenWidth() / 2.0 - 50,
            rl.GetScreenHeight() / 2.0 - 50,
            100,
            100,
        )
        self.speed = 3

    def Draw(self):
        rl.DrawRectangleRec(self.position, rl.Color.Red())

    def Update(self):
        x = self.position.GetX()
        y = self.position.GetY()

        if rl.IsKeyDown(rl.KeyboardKey.KEY_UP):
            y -= self.speed
        if rl.IsKeyDown(rl.KeyboardKey.KEY_DOWN):
            y += self.speed
        if rl.IsKeyDown(rl.KeyboardKey.KEY_RIGHT):
            x += self.speed
        if rl.IsKeyDown(rl.KeyboardKey.KEY_LEFT):
            x -= self.speed

        self.position.SetX(x)
        self.position.SetY(y)
