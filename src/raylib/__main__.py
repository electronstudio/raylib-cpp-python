from . import *

window = Window(800, 450, "Raylib test")
camera = Camera3D(Vector3(18.0, 16.0, 18.0), Vector3(0.0, 0.0, 0.0), Vector3(0.0, 1.0, 0.0), 45.0, 0)

while not window.ShouldClose():
    camera.Update(CameraMode.CAMERA_ORBITAL)
    window.BeginDrawing()
    window.ClearBackground(Color.White())
    BeginMode3D(camera)
    DrawGrid(20, 1.0)
    EndMode3D()
    DrawText("Raylib is working", 190, 200, 20, Color.Violet())
    DrawFPS(20, 20)
    EndDrawing()
window.Close()
