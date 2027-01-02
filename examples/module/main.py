import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    textPosition = rl.Vector2(100, 180).Add(rl.Vector2(20, 20))

    window = rl.Window(screenWidth, screenHeight, "raylib-cpp - modules example")

    while not window.ShouldClose():
        window.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())
        rl.DrawText(
            "Congrats! You imported raylib as a module!",
            int(textPosition.GetX()),
            int(textPosition.GetY()),
            20,
            rl.Color.LightGray(),
        )
        window.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
