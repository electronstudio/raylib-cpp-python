import os

import raylib as rl

# Allow running from the repository root as well as from build/examples.
if not os.path.isdir("resources"):
    _res_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "raylib-cpp", "build", "examples")
    )
    if os.path.isdir(os.path.join(_res_dir, "resources")):
        os.chdir(_res_dir)

MAX_FONTS = 8


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [text] example - raylib fonts")
    textColor = rl.Color.DarkGray()

    fontPaths = [
        "resources/fonts/alagard.png",
        "resources/fonts/pixelplay.png",
        "resources/fonts/mecha.png",
        "resources/fonts/setback.png",
        "resources/fonts/romulus.png",
        "resources/fonts/pixantiqua.png",
        "resources/fonts/alpha_beta.png",
        "resources/fonts/jupiter_crash.png",
    ]

    fonts = []
    for path in fontPaths:
        font = rl.Font()
        font.Load(path)
        fonts.append(font)

    messages = [
        "ALAGARD FONT designed by Hewett Tsoi",
        "PIXELPLAY FONT designed by Aleksander Shevchuk",
        "MECHA FONT designed by Captain Falcon",
        "SETBACK FONT designed by Brian Kent (AEnigma)",
        "ROMULUS FONT designed by Hewett Tsoi",
        "PIXANTIQUA FONT designed by Gerhard Grossmann",
        "ALPHA_BETA FONT designed by Brian Kent (AEnigma)",
        "JUPITER_CRASH FONT designed by Brian Kent (AEnigma)",
    ]

    spacings = [2, 4, 8, 4, 3, 4, 4, 1]

    positions = []
    for i in range(MAX_FONTS):
        size = rl.MeasureTextEx(
            fonts[i],
            messages[i],
            float(fonts[i].GetBaseSize() * 2),
            float(spacings[i]),
        )
        positions.append(
            rl.Vector2(
                screenWidth / 2 - size.x / 2,
                60 + fonts[i].GetBaseSize() + 45 * i,
            )
        )

    positions[3].SetY(positions[3].GetY() + 8)
    positions[4].SetY(positions[4].GetY() + 2)
    positions[7].SetY(positions[7].GetY() - 8)

    colors = [
        rl.Color.Maroon(),
        rl.Color.Orange(),
        rl.Color.DarkGreen(),
        rl.Color.DarkBlue(),
        rl.Color.DarkPurple(),
        rl.Color.Lime(),
        rl.Color.Gold(),
        rl.Color.Red(),
    ]

    while not window.ShouldClose():
        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        textColor.DrawText("free fonts included with raylib", 250, 20, 20)
        textColor.DrawLine(220, 50, 590, 50)

        for i in range(MAX_FONTS):
            rl.DrawTextEx(
                fonts[i],
                messages[i],
                positions[i],
                float(fonts[i].GetBaseSize() * 2),
                float(spacings[i]),
                colors[i],
            )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
