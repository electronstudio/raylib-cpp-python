import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [core] example - generate random values")

    framesCounter = 0
    randValue = rl.GetRandomValue(-8, 5)

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        framesCounter += 1

        if ((framesCounter // 120) % 2) == 1:
            randValue = rl.GetRandomValue(-8, 5)
            framesCounter = 0

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        rl.DrawText(
            "Every 2 seconds a new random value is generated:",
            130,
            100,
            20,
            rl.Color.Maroon(),
        )
        rl.DrawText(str(randValue), 360, 180, 80, rl.Color.LightGray())

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
