import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [core] example - mouse input")

    ballPosition = rl.Vector2(-100.0, -100.0)
    ballColor = rl.Color.DarkBlue()
    textColor = rl.Color.DarkGray()

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        mouse = rl.GetMousePosition()
        ballPosition = rl.Vector2(mouse.x, mouse.y)

        if rl.IsMouseButtonPressed(rl.MouseButton.MOUSE_BUTTON_LEFT):
            ballColor = rl.Color.Maroon()
        elif rl.IsMouseButtonPressed(rl.MouseButton.MOUSE_BUTTON_MIDDLE):
            ballColor = rl.Color.Lime()
        elif rl.IsMouseButtonPressed(rl.MouseButton.MOUSE_BUTTON_RIGHT):
            ballColor = rl.Color.DarkBlue()

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        ballPosition.DrawCircle(40.0, ballColor)
        textColor.DrawText(
            "move ball with mouse and click mouse button to change color",
            10,
            10,
            20,
        )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
