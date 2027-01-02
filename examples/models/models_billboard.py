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

    window = rl.Window(screenWidth, screenHeight, "raylib [models] example - drawing billboards")

    camera = rl.Camera3D(
        rl.Vector3(5.0, 4.0, 5.0),
        rl.Vector3(0.0, 2.0, 0.0),
        rl.Vector3(0.0, 1.0, 0.0),
        45.0,
        rl.CameraProjection.CAMERA_PERSPECTIVE,
    )

    bill = rl.Texture()
    bill.Load("resources/billboard.png")
    billPosition = rl.Vector3(0.0, 2.0, 0.0)

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        camera.Update(rl.CameraMode.CAMERA_ORBITAL)

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        camera.BeginMode()
        rl.DrawGrid(10, 1.0)
        bill.DrawBillboard(camera, billPosition, 2.0, rl.Color.White())
        camera.EndMode()

        rl.DrawFPS(10, 10)

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
