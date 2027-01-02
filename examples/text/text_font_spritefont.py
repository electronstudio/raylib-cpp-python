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

    window = rl.Window(screenWidth, screenHeight, "raylib [text] example - sprite fonts usage")

    msg1 = "THIS IS A custom SPRITE FONT..."
    msg2 = "...and this is ANOTHER CUSTOM font..."
    msg3 = "...and a THIRD one! GREAT! :D"

    font1 = rl.Font()
    font1.Load("resources/custom_mecha.png")
    font2 = rl.Font()
    font2.Load("resources/custom_alagard.png")
    font3 = rl.Font()
    font3.Load("resources/custom_jupiter_crash.png")

    size1 = rl.MeasureTextEx(font1, msg1, float(font1.GetBaseSize()), -3.0)
    size2 = rl.MeasureTextEx(font2, msg2, float(font2.GetBaseSize()), -2.0)
    size3 = rl.MeasureTextEx(font3, msg3, float(font3.GetBaseSize()), 2.0)

    fontPosition1 = rl.Vector2(
        screenWidth / 2 - size1.x / 2,
        screenHeight / 2 - font1.GetBaseSize() / 2 - 80,
    )
    fontPosition2 = rl.Vector2(
        screenWidth / 2 - size2.x / 2,
        screenHeight / 2 - font2.GetBaseSize() / 2 - 10,
    )
    fontPosition3 = rl.Vector2(
        screenWidth / 2 - size3.x / 2,
        screenHeight / 2 - font3.GetBaseSize() / 2 + 50,
    )

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        rl.DrawTextEx(
            font1,
            msg1,
            fontPosition1,
            float(font1.GetBaseSize()),
            -3.0,
            rl.Color.White(),
        )
        rl.DrawTextEx(
            font2,
            msg2,
            fontPosition2,
            float(font2.GetBaseSize()),
            -2.0,
            rl.Color.White(),
        )
        rl.DrawTextEx(
            font3,
            msg3,
            fontPosition3,
            float(font3.GetBaseSize()),
            2.0,
            rl.Color.White(),
        )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
