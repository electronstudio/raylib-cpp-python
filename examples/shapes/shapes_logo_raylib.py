import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [shapes] example - raylib logo using shapes")
    foreground = rl.Color(0, 68, 130)
    background = rl.Color.RayWhite()

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        rl.BeginDrawing()
        window.ClearBackground(background)

        foreground.DrawRectangle(screenWidth // 2 - 128, screenHeight // 2 - 128, 256, 256)
        background.DrawRectangle(screenWidth // 2 - 112, screenHeight // 2 - 112, 224, 224)
        foreground.DrawText("raylib", screenWidth // 2 - 44, screenHeight // 2 + 24, 50)
        foreground.DrawText("cpp", screenWidth // 2 - 74, screenHeight // 2 + 54, 50)

        rl.DrawText("this is NOT a texture!", 350, 370, 10, rl.Color.Gray())

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
