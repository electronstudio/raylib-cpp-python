import raylib as rl

screenWidth = 800
screenHeight = 450


def UpdateDrawFrame():
    rl.BeginDrawing()
    rl.ClearBackground(rl.Color.RayWhite())
    rl.DrawText(
        "Congrats! You created your first raylib-cpp window!",
        190,
        200,
        20,
        rl.Color.LightGray(),
    )
    rl.EndDrawing()


def main():
    window = rl.Window(
        screenWidth,
        screenHeight,
        "raylib-cpp [core] example - basic window",
    )

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        UpdateDrawFrame()

    return 0


if __name__ == "__main__":
    main()
