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

    window = rl.Window(screenWidth, screenHeight, "raylib [text] example - font filters")

    font = rl.Font()
    font.Load("resources/KAISG.ttf", 96, [])

    font.GetTexture().GenMipmaps()

    msg = rl.Text("Loaded Font", font.GetBaseSize(), rl.Color.Black(), font)

    fontPosition = rl.Vector2(40.0, screenHeight / 2.0 - 80.0)

    font.GetTexture().SetFilter(rl.TextureFilter.TEXTURE_FILTER_POINT)
    currentFontFilter = 0

    rl.SetTargetFPS(60)

    while not rl.WindowShouldClose():
        msg.SetFontSize(msg.GetFontSize() + rl.GetMouseWheelMove() * 4.0)

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_ONE):
            font.GetTexture().SetFilter(rl.TextureFilter.TEXTURE_FILTER_POINT)
            currentFontFilter = 0
        elif rl.IsKeyPressed(rl.KeyboardKey.KEY_TWO):
            font.GetTexture().SetFilter(rl.TextureFilter.TEXTURE_FILTER_BILINEAR)
            currentFontFilter = 1
        elif rl.IsKeyPressed(rl.KeyboardKey.KEY_THREE):
            font.GetTexture().SetFilter(rl.TextureFilter.TEXTURE_FILTER_TRILINEAR)
            currentFontFilter = 2

        textSize = rl.MeasureTextEx(
            font,
            msg.GetText(),
            msg.GetFontSize(),
            msg.GetSpacing(),
        )

        if rl.IsKeyDown(rl.KeyboardKey.KEY_LEFT):
            fontPosition.SetX(fontPosition.GetX() - 10)
        elif rl.IsKeyDown(rl.KeyboardKey.KEY_RIGHT):
            fontPosition.SetX(fontPosition.GetX() + 10)

        # NOTE: Dropped-file path iteration is not exposed by the Python binding,
        # so dynamic TTF replacement via drag-and-drop is omitted.

        rl.BeginDrawing()
        rl.ClearBackground(rl.Color.RayWhite())

        rl.DrawText("Use mouse wheel to change font size", 20, 20, 10, rl.Color.Gray())
        rl.DrawText("Use KEY_RIGHT and KEY_LEFT to move text", 20, 40, 10, rl.Color.Gray())
        rl.DrawText("Use 1, 2, 3 to change texture filter", 20, 60, 10, rl.Color.Gray())
        rl.DrawText("Drop a new TTF font for dynamic loading", 20, 80, 10, rl.Color.DarkGray())

        rl.DrawTextEx(
            msg.GetFont(),
            msg.GetText(),
            fontPosition,
            msg.GetFontSize(),
            msg.GetSpacing(),
            msg.GetColor(),
        )

        rl.DrawRectangle(0, screenHeight - 80, screenWidth, 80, rl.Color.LightGray())
        rl.DrawText(
            f"Font size: {msg.GetFontSize():02.02f}",
            20,
            screenHeight - 50,
            10,
            rl.Color.DarkGray(),
        )
        rl.DrawText(
            f"Text size: [{textSize.x:02.02f}, {textSize.y:02.02f}]",
            20,
            screenHeight - 30,
            10,
            rl.Color.DarkGray(),
        )
        rl.DrawText("CURRENT TEXTURE FILTER:", 250, 400, 20, rl.Color.Gray())

        if currentFontFilter == 0:
            rl.DrawText("POINT", 570, 400, 20, rl.Color.Black())
        elif currentFontFilter == 1:
            rl.DrawText("BILINEAR", 570, 400, 20, rl.Color.Black())
        else:
            rl.DrawText("TRILINEAR", 570, 400, 20, rl.Color.Black())

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
