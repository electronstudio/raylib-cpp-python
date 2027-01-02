import os

import raylib as rl

# Allow running from the repository root as well as from build/examples.
if not os.path.isdir("resources"):
    _res_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "raylib-cpp", "build", "examples")
    )
    if os.path.isdir(os.path.join(_res_dir, "resources")):
        os.chdir(_res_dir)

MAX_BATCH_ELEMENTS = 8192


class Bunny:
    def __init__(self):
        mouse = rl.GetMousePosition()
        self.x = mouse.x
        self.y = mouse.y
        self.vx = float(rl.GetRandomValue(-250, 250)) / 60.0
        self.vy = float(rl.GetRandomValue(-250, 250)) / 60.0
        self.color = rl.Color(
            rl.GetRandomValue(50, 240),
            rl.GetRandomValue(80, 240),
            rl.GetRandomValue(100, 240),
        )

    def Update(self, texBunny):
        self.x += self.vx
        self.y += self.vy

        if (
            (self.x + texBunny.GetWidth() / 2) > rl.GetScreenWidth()
            or (self.x + texBunny.GetWidth() / 2) < 0
        ):
            self.vx *= -1
        if (
            (self.y + texBunny.GetHeight() / 2) > rl.GetScreenHeight()
            or (self.y + texBunny.GetHeight() / 2 - 40) < 0
        ):
            self.vy *= -1


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [textures] example - bunnymark")

    texBunny = rl.Texture()
    texBunny.Load("resources/wabbit_alpha.png")

    bunnies = []

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        if rl.IsMouseButtonDown(rl.MouseButton.MOUSE_BUTTON_LEFT):
            for _ in range(100):
                bunnies.append(Bunny())

        for bunny in bunnies:
            bunny.Update(texBunny)

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        for bunny in bunnies:
            texBunny.Draw(rl.Vector2(bunny.x, bunny.y), bunny.color)

        rl.DrawRectangle(0, 0, screenWidth, 40, rl.Color.Black())
        rl.DrawText(f"bunnies: {len(bunnies)}", 120, 10, 20, rl.Color.Green())
        rl.DrawText(
            f"batched draw calls: {1 + len(bunnies) // MAX_BATCH_ELEMENTS}",
            320,
            10,
            20,
            rl.Color.Maroon(),
        )

        rl.DrawFPS(10, 10)

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
