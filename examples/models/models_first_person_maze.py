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

    window = rl.Window(screenWidth, screenHeight, "raylib [models] example - first person maze")

    camera = rl.Camera3D(
        rl.Vector3(0.2, 0.4, 0.2),
        rl.Vector3(0.0, 0.0, 0.0),
        rl.Vector3(0.0, 1.0, 0.0),
        45.0,
    )

    imMap = rl.Image("resources/cubicmap.png")

    cubicmap = rl.Texture()
    cubicmap.Load(imMap)

    mesh = rl.MeshUnmanaged.Cubicmap(imMap, rl.Vector3(1.0, 1.0, 1.0))
    model = rl.Model()
    model.Load(mesh)

    texture = rl.Texture()
    texture.Load("resources/cubicmap_atlas.png")

    # NOTE: Model material arrays are not directly exposed by the Python binding;
    # build a Material and assign its albedo/diffuse texture, then install it.
    material = rl.Material()
    material.SetTexture(
        int(rl.MaterialMapIndex.MATERIAL_MAP_ALBEDO),
        texture,
    )
    model.SetMaterials(material)

    mapWidth = imMap.GetWidth()
    mapHeight = imMap.GetHeight()
    collisionMap = [
        imMap.GetColor(x, y).GetR() == 255
        for y in range(mapHeight)
        for x in range(mapWidth)
    ]
    imMap.Unload()

    mapPosition = rl.Vector3(-16.0, 0.0, -8.0)
    cameraPos = camera.GetPosition()
    playerPosition = rl.Vector3(cameraPos.x, cameraPos.y, cameraPos.z)

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        oldCamPos = camera.GetPosition()

        camera.Update(rl.CameraMode.CAMERA_FIRST_PERSON)

        camPos = camera.GetPosition()
        playerPos = rl.Vector2(camPos.x, camPos.z)
        playerRadius = 0.1

        mapX = mapPosition.GetX()
        mapZ = mapPosition.GetZ()

        playerCellX = int(playerPos.GetX() - mapX + 0.5)
        playerCellY = int(playerPos.GetY() - mapZ + 0.5)

        if playerCellX < 0:
            playerCellX = 0
        elif playerCellX >= mapWidth:
            playerCellX = mapWidth - 1

        if playerCellY < 0:
            playerCellY = 0
        elif playerCellY >= mapHeight:
            playerCellY = mapHeight - 1

        for y in range(mapHeight):
            for x in range(mapWidth):
                if collisionMap[y * mapWidth + x] and playerPos.CheckCollisionCircle(
                    playerRadius,
                    rl.Rectangle(
                        mapX - 0.5 + x * 1.0,
                        mapZ - 0.5 + y * 1.0,
                        1.0,
                        1.0,
                    ),
                ):
                    camera.SetPosition(
                        rl.Vector3(oldCamPos.x, oldCamPos.y, oldCamPos.z)
                    )

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        camera.BeginMode()
        model.Draw(mapPosition)
        camera.EndMode()

        mapRectX = rl.GetScreenWidth() - cubicmap.GetWidth() * 4 - 20
        cubicmap.Draw(rl.Vector2(float(mapRectX), 20.0), 0.0, 4.0, rl.Color.White())
        rl.DrawRectangleLines(
            mapRectX,
            20,
            cubicmap.GetWidth() * 4,
            cubicmap.GetHeight() * 4,
            rl.Color.Green(),
        )

        rl.DrawRectangle(
            mapRectX + playerCellX * 4,
            20 + playerCellY * 4,
            4,
            4,
            rl.Color.Red(),
        )

        rl.DrawFPS(10, 10)

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
