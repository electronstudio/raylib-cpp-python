import raylib as rl


def main():
    windowWidth = 800
    windowHeight = 450

    window = rl.Window(
        windowWidth,
        windowHeight,
        "raylib [core] example - window scale letterbox",
        flags=int(rl.ConfigFlags.FLAG_WINDOW_RESIZABLE)
        | int(rl.ConfigFlags.FLAG_VSYNC_HINT),
    )
    window.SetMinSize(320, 240)

    gameScreenWidth = 640
    gameScreenHeight = 480

    target = rl.RenderTexture()
    target.Load(gameScreenWidth, gameScreenHeight)
    target.GetTexture().SetFilter(rl.TextureFilter.TEXTURE_FILTER_BILINEAR)

    colors = [
        rl.Color(
            rl.GetRandomValue(100, 250),
            rl.GetRandomValue(50, 150),
            rl.GetRandomValue(10, 100),
            255,
        )
        for _ in range(10)
    ]

    window.SetTargetFPS(60)

    while not window.ShouldClose():
        scale = min(
            rl.GetScreenWidth() / float(gameScreenWidth),
            rl.GetScreenHeight() / float(gameScreenHeight),
        )

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_SPACE):
            for i in range(10):
                colors[i] = rl.Color(
                    rl.GetRandomValue(100, 250),
                    rl.GetRandomValue(50, 150),
                    rl.GetRandomValue(10, 100),
                    255,
                )

        mouse = rl.GetMousePosition()
        vx = (
            mouse.x - (rl.GetScreenWidth() - (gameScreenWidth * scale)) * 0.5
        ) / scale
        vy = (
            mouse.y - (rl.GetScreenHeight() - (gameScreenHeight * scale)) * 0.5
        ) / scale
        virtualMouse = rl.Vector2(vx, vy).Clamp(
            rl.Vector2.Zero(), rl.Vector2(gameScreenWidth, gameScreenHeight)
        )

        target.BeginMode()
        rl.ClearBackground(rl.Color.RayWhite())

        for i in range(10):
            rl.DrawRectangle(
                0,
                (gameScreenHeight // 10) * i,
                gameScreenWidth,
                gameScreenHeight // 10,
                colors[i],
            )

        rl.DrawText(
            "If executed inside a window,\nyou can resize the window,\nand see the screen scaling!",
            10,
            25,
            20,
            rl.Color.White(),
        )
        rl.DrawText(
            f"Default Mouse: [{int(mouse.x)} , {int(mouse.y)}]",
            350,
            25,
            20,
            rl.Color.Green(),
        )
        rl.DrawText(
            f"Virtual Mouse: [{int(virtualMouse.GetX())} , {int(virtualMouse.GetY())}]",
            350,
            55,
            20,
            rl.Color.Yellow(),
        )
        target.EndMode()

        rl.BeginDrawing()
        rl.ClearBackground(rl.Color.Black())

        targetTexture = target.GetTexture()
        targetTexture.Draw(
            rl.Rectangle(
                0.0,
                0.0,
                float(targetTexture.GetWidth()),
                -float(targetTexture.GetHeight()),
            ),
            rl.Rectangle(
                (rl.GetScreenWidth() - (gameScreenWidth * scale)) * 0.5,
                (rl.GetScreenHeight() - (gameScreenHeight * scale)) * 0.5,
                gameScreenWidth * scale,
                gameScreenHeight * scale,
            ),
            rl.Vector2.Zero(),
            0.0,
            rl.Color.White(),
        )
        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
