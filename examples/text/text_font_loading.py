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

    window = rl.Window(screenWidth, screenHeight, "raylib [text] example - font loading")

    msg = (
        "!\"#$%&'()*+,-./"
        "0123456789:;<=>?@ABCDEFGHI\nJKLMNOPQRSTUVWXYZ[]^_`abcdefghijklmn\n"
        "opqrstuvwxyz{|}~"
        "¿ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓ\nÔÕÖ×ØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõö÷\n"
        "øùúûüýþÿ"
    )

    fontBm = rl.Font()
    fontBm.Load("resources/pixantiqua.fnt")

    fontTtf = rl.Font()
    fontTtf.Load("resources/pixantiqua.ttf", 32, list(range(32, 282)))

    useTtf = False

    window.SetTargetFPS(60)

    while not window.ShouldClose():
        if rl.IsKeyDown(rl.KeyboardKey.KEY_SPACE):
            useTtf = True
        else:
            useTtf = False

        window.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        rl.DrawText("Hold SPACE to use TTF generated font", 20, 20, 20, rl.Color.LightGray())

        if not useTtf:
            rl.DrawTextEx(
                fontBm,
                msg,
                rl.Vector2(20.0, 100.0),
                float(fontBm.GetBaseSize()),
                2.0,
                rl.Color.Maroon(),
            )
            rl.DrawText(
                "Using BMFont (Angelcode) imported",
                20,
                rl.GetScreenHeight() - 30,
                20,
                rl.Color.Gray(),
            )
        else:
            rl.DrawTextEx(
                fontTtf,
                msg,
                rl.Vector2(20.0, 100.0),
                float(fontTtf.GetBaseSize()),
                2.0,
                rl.Color.Lime(),
            )
            rl.DrawText(
                "Using TTF font generated",
                20,
                rl.GetScreenHeight() - 30,
                20,
                rl.Color.Gray(),
            )

        window.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
