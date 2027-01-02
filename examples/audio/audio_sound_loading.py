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

    window = rl.Window(
        screenWidth,
        screenHeight,
        "raylib [audio] example - sound loading and playing",
    )

    audio = rl.AudioDevice()

    fxWav = rl.Sound()
    fxWav.Load("resources/sound.wav")

    fxOgg = rl.Sound()
    fxOgg.Load("resources/target.ogg")

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_SPACE):
            fxWav.Play()
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_ENTER):
            fxOgg.Play()

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        rl.DrawText("Press SPACE to PLAY the WAV sound!", 200, 180, 20, rl.Color.LightGray())
        rl.DrawText("Press ENTER to PLAY the OGG sound!", 200, 220, 20, rl.Color.LightGray())

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
