import os

import raylib as rl

# Allow running from the repository root as well as from build/examples.
if not os.path.isdir("resources"):
    _res_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "raylib-cpp", "build", "examples")
    )
    if os.path.isdir(os.path.join(_res_dir, "resources")):
        os.chdir(_res_dir)


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [textures] example - image drawing")
    darkGray = rl.Color.DarkGray()

    cat = rl.Image("resources/cat.png")
    cat.Crop(rl.Rectangle(100, 10, 280, 380))
    cat.FlipHorizontal()
    cat.Resize(150, 200)

    parrots = rl.Image("resources/parrots.png")

    parrots.Draw(
        cat,
        rl.Rectangle(0, 0, cat.GetWidth(), cat.GetHeight()),
        rl.Rectangle(30, 40, cat.GetWidth() * 1.5, cat.GetHeight() * 1.5),
    )
    parrots.Crop(rl.Rectangle(0, 50, parrots.GetWidth(), parrots.GetHeight() - 100))

    font = rl.Font()
    font.Load("resources/custom_jupiter_crash.png")

    parrots.DrawText(
        font,
        "PARROTS & CAT",
        rl.Vector2(300, 230),
        float(font.GetBaseSize()),
        -2.0,
        rl.Color.White(),
    )

    texture = rl.Texture()
    texture.Load(parrots)

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        x = screenWidth // 2 - texture.GetWidth() // 2
        y = screenHeight // 2 - texture.GetHeight() // 2 - 40

        texture.Draw(x, y)
        darkGray.DrawRectangleLines(x, y, texture.GetWidth(), texture.GetHeight())

        darkGray.DrawText(
            "We are drawing only one texture from various images composed!",
            240,
            350,
            10,
        )
        darkGray.DrawText(
            "Source images have been cropped, scaled, flipped and copied one over the other.",
            190,
            370,
            10,
        )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
