import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [shapes] example - collision area")

    boxA = rl.Rectangle(10, rl.GetScreenHeight() / 2 - 50, 200, 100)
    boxASpeedX = 4

    boxB = rl.Rectangle(
        rl.GetScreenWidth() / 2 - 30,
        rl.GetScreenHeight() / 2 - 30,
        60,
        60,
    )

    boxCollision = rl.Rectangle(0, 0, 0, 0)

    screenUpperLimit = 40

    pause = False
    collision = False

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        if not pause:
            boxA.SetX(boxA.GetX() + boxASpeedX)

        if (
            (boxA.GetX() + boxA.GetWidth()) >= rl.GetScreenWidth()
            or boxA.GetX() <= 0
        ):
            boxASpeedX *= -1

        boxB.SetX(rl.GetMouseX() - boxB.GetWidth() / 2)
        boxB.SetY(rl.GetMouseY() - boxB.GetHeight() / 2)

        if (boxB.GetX() + boxB.GetWidth()) >= rl.GetScreenWidth():
            boxB.SetX(rl.GetScreenWidth() - boxB.GetWidth())
        elif boxB.GetX() <= 0:
            boxB.SetX(0)

        if (boxB.GetY() + boxB.GetHeight()) >= rl.GetScreenHeight():
            boxB.SetY(rl.GetScreenHeight() - boxB.GetHeight())
        elif boxB.GetY() <= screenUpperLimit:
            boxB.SetY(screenUpperLimit)

        collision = boxA.CheckCollision(boxB)

        if collision:
            boxCollision = boxA.GetCollision(boxB)

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_SPACE):
            pause = not pause

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        rl.DrawRectangle(
            0,
            0,
            screenWidth,
            screenUpperLimit,
            rl.Color.Red() if collision else rl.Color.Black(),
        )

        rl.DrawRectangleRec(boxA, rl.Color.Gold())
        rl.DrawRectangleRec(boxB, rl.Color.Blue())

        if collision:
            rl.DrawRectangleRec(boxCollision, rl.Color.Lime())

            rl.DrawText(
                "COLLISION!",
                rl.GetScreenWidth() // 2 - rl.MeasureText("COLLISION!", 20) // 2,
                screenUpperLimit // 2 - 10,
                20,
                rl.Color.Black(),
            )

            rl.DrawText(
                f"Collision Area: {int(boxCollision.GetWidth()) * int(boxCollision.GetHeight())}",
                rl.GetScreenWidth() // 2 - 100,
                screenUpperLimit + 10,
                20,
                rl.Color.Black(),
            )

        rl.DrawFPS(10, 10)

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
