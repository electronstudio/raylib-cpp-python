import raylib as rl


def main():
    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [core] example - 3d camera free")

    camera = rl.Camera3D(
        rl.Vector3(10.0, 10.0, 10.0),
        rl.Vector3(0.0, 0.0, 0.0),
        rl.Vector3(0.0, 1.0, 0.0),
        45.0,
        rl.CameraProjection.CAMERA_PERSPECTIVE,
    )

    cubePosition = rl.Vector3(0.0, 0.0, 0.0)

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        camera.Update(rl.CameraMode.CAMERA_THIRD_PERSON)

        cubeScreenPosition = rl.GetWorldToScreen(
            rl.Vector3(
                cubePosition.GetX(),
                cubePosition.GetY() + 2.5,
                cubePosition.GetZ(),
            ),
            camera,
        )

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        camera.BeginMode()
        rl.DrawCube(cubePosition, 2.0, 2.0, 2.0, rl.Color.Red())
        rl.DrawCubeWires(cubePosition, 2.0, 2.0, 2.0, rl.Color.Maroon())
        rl.DrawGrid(10, 1.0)
        camera.EndMode()

        rl.DrawText(
            "Enemy: 100 / 100",
            int(cubeScreenPosition.x - rl.MeasureText("Enemy: 100/100", 20) / 2),
            int(cubeScreenPosition.y),
            20,
            rl.Color.Black(),
        )
        rl.DrawText(
            "Text is always on top of the cube",
            (screenWidth - rl.MeasureText("Text is always on top of the cube", 20)) // 2,
            25,
            20,
            rl.Color.Gray(),
        )

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
