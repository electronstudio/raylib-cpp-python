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
        "raylib [audio] example - music playing (streaming)",
    )

    audio = rl.AudioDevice()

    music = rl.Music()
    music.Load("resources/target.ogg")
    music.Play()

    timePlayed = 0.0
    pause = False

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        music.Update()

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_SPACE):
            music.Stop()
            music.Play()

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_P):
            pause = not pause
            if pause:
                music.Pause()
            else:
                music.Resume()

        timePlayed = music.GetTimePlayed() / music.GetTimeLength() * 400.0
        if timePlayed > 400.0:
            music.Stop()

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        rl.DrawText("MUSIC SHOULD BE PLAYING!", 255, 150, 20, rl.Color.LightGray())

        rl.DrawRectangle(200, 200, 400, 12, rl.Color.LightGray())
        rl.DrawRectangle(200, 200, int(timePlayed), 12, rl.Color.Maroon())
        rl.DrawRectangleLines(200, 200, 400, 12, rl.Color.Gray())

        rl.DrawText("PRESS SPACE TO RESTART MUSIC", 215, 250, 20, rl.Color.LightGray())
        rl.DrawText("PRESS P TO PAUSE/RESUME MUSIC", 208, 280, 20, rl.Color.LightGray())

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
