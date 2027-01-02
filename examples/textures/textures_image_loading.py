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

    window = rl.Window(screenWidth, screenHeight, "raylib [textures] example - image loading")

    texture = rl.Texture()
    texture.Load("resources/raylib_logo.png")
    textColor = rl.Color.LightGray()

    while not window.ShouldClose():
        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        texture.Draw(
            screenWidth // 2 - texture.GetWidth() // 2,
            screenHeight // 2 - texture.GetHeight() // 2,
        )

        textColor.DrawText(
            "this IS a texture loaded from an image!",
            300,
            370,
            10,
        )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
