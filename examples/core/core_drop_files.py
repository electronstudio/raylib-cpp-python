import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [core] example - drop files")

    droppedFiles = []

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        if rl.IsFileDropped():
            # NOTE: The Python binding exposes FilePathList.count only;
            # individual dropped file paths are not exposed.
            files = rl.LoadDroppedFiles()
            droppedFiles = [f"dropped file {i + 1}" for i in range(files.count)]

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        if not droppedFiles:
            rl.DrawText("Drop your files to this window!", 100, 40, 20, rl.Color.DarkGray())
        else:
            rl.DrawText("Dropped files:", 100, 40, 20, rl.Color.DarkGray())

            for i, droppedFile in enumerate(droppedFiles):
                if i % 2 == 0:
                    rl.DrawRectangle(
                        0,
                        85 + 40 * i,
                        screenWidth,
                        40,
                        rl.Fade(rl.Color.LightGray(), 0.5),
                    )
                else:
                    rl.DrawRectangle(
                        0,
                        85 + 40 * i,
                        screenWidth,
                        40,
                        rl.Fade(rl.Color.LightGray(), 0.3),
                    )

                rl.DrawText(droppedFile, 120, 100 + 40 * i, 10, rl.Color.Gray())

            rl.DrawText(
                "Drop new files...",
                100,
                110 + 40 * len(droppedFiles),
                20,
                rl.Color.DarkGray(),
            )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
