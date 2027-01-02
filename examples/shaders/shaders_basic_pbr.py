"""Python conversion of raylib-cpp/examples/shaders/shaders_basic_pbr.cpp.

Cannot run with the current Python module because it lacks:

* ``SetShaderValue`` / ``SetShaderValueV`` (skipped by Mirror Bridge due to
  pointer parameters) and scalar/vector ``Shader.SetValue`` overloads.
* A usable ``raylib::Shader`` file constructor / location table (``Shader.locs``).
* Indexable ``Model.materials`` / ``Material.maps`` arrays: ``Model.GetMaterials``
  returns a raw RMaterial (only shader/params) without map textures/colors.

The example raises a clear error before using those APIs.
"""

import raylib as rl

MAX_LIGHTS = 4

LIGHT_DIRECTIONAL = 0
LIGHT_POINT = 1
LIGHT_SPOT = 2


class Light:
    def __init__(self):
        self.type = 0
        self.enabled = 1
        self.position = rl.Vector3()
        self.target = rl.Vector3()
        self.color = [0.0, 0.0, 0.0, 0.0]
        self.intensity = 0.0
        self.typeLoc = -1
        self.enabledLoc = -1
        self.positionLoc = -1
        self.targetLoc = -1
        self.colorLoc = -1
        self.intensityLoc = -1


def create_light(index, light_type, position, target, color, intensity, shader):
    light = Light()
    light.enabled = 1
    light.type = light_type
    light.position = position
    light.target = target
    light.color = [
        color.GetR() / 255.0,
        color.GetG() / 255.0,
        color.GetB() / 255.0,
        color.GetA() / 255.0,
    ]
    light.intensity = intensity

    light.enabledLoc = shader.GetLocation(f"lights[{index}].enabled")
    light.typeLoc = shader.GetLocation(f"lights[{index}].type")
    light.positionLoc = shader.GetLocation(f"lights[{index}].position")
    light.targetLoc = shader.GetLocation(f"lights[{index}].target")
    light.colorLoc = shader.GetLocation(f"lights[{index}].color")
    light.intensityLoc = shader.GetLocation(f"lights[{index}].intensity")

    update_light(shader, light)
    return light


def update_light(shader, light):
    rl.SetShaderValue(
        shader,
        light.enabledLoc,
        light.enabled,
        rl.ShaderUniformDataType.SHADER_UNIFORM_INT,
    )
    rl.SetShaderValue(
        shader,
        light.typeLoc,
        light.type,
        rl.ShaderUniformDataType.SHADER_UNIFORM_INT,
    )
    rl.SetShaderValue(
        shader,
        light.positionLoc,
        [
            light.position.GetX(),
            light.position.GetY(),
            light.position.GetZ(),
        ],
        rl.ShaderUniformDataType.SHADER_UNIFORM_VEC3,
    )
    rl.SetShaderValue(
        shader,
        light.targetLoc,
        [light.target.GetX(), light.target.GetY(), light.target.GetZ()],
        rl.ShaderUniformDataType.SHADER_UNIFORM_VEC3,
    )
    rl.SetShaderValue(
        shader,
        light.colorLoc,
        light.color,
        rl.ShaderUniformDataType.SHADER_UNIFORM_VEC4,
    )
    rl.SetShaderValue(
        shader,
        light.intensityLoc,
        light.intensity,
        rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT,
    )


def main():
    if not hasattr(rl, "SetShaderValue"):
        raise NotImplementedError(
            "Cannot convert/run shaders_basic_pbr.py: raylib Python module is missing "
            "SetShaderValue/SetShaderValueV and vector Shader.SetValue overloads; "
            "Model.materials/Material.maps arrays are also not exposed for PBR map setup."
        )

    screenWidth = 800
    screenHeight = 450

    rl.SetConfigFlags(int(rl.ConfigFlags.FLAG_MSAA_4X_HINT))
    rl.InitWindow(screenWidth, screenHeight, "raylib [shaders] example - basic pbr")

    camera = rl.Camera3D()
    camera.SetPosition(rl.Vector3(2.0, 2.0, 6.0))
    camera.SetTarget(rl.Vector3(0.0, 0.5, 0.0))
    camera.SetUp(rl.Vector3(0.0, 1.0, 0.0))
    camera.SetFovy(45.0)
    camera.SetProjection(rl.CameraProjection.CAMERA_PERSPECTIVE)

    GLSL_VERSION = 330
    shader = rl.ShaderUnmanaged(
        f"resources/shaders/glsl{GLSL_VERSION}/pbr.vs",
        f"resources/shaders/glsl{GLSL_VERSION}/pbr.fs",
    )

    # Missing: shader.locs[SHADER_LOC_MAP_ALBEDO] = GetShaderLocation(shader, "albedoMap")
    # and the other SHADER_LOC_* assignments + scalar/vector uniform updates.

    car = rl.Model()
    car.Load("resources/models/old_car_new.glb")
    floor = rl.Model()
    floor.Load("resources/models/plane.glb")

    # Missing: car.materials[0].shader / maps[...] are not accessible.
    lights = [
        create_light(
            0,
            LIGHT_POINT,
            rl.Vector3(-1.0, 1.0, -2.0),
            rl.Vector3.Zero(),
            rl.Color.Yellow(),
            4.0,
            shader,
        ),
        create_light(
            1,
            LIGHT_POINT,
            rl.Vector3(2.0, 1.0, 1.0),
            rl.Vector3.Zero(),
            rl.Color.Green(),
            3.3,
            shader,
        ),
        create_light(
            2,
            LIGHT_POINT,
            rl.Vector3(-2.0, 1.0, 1.0),
            rl.Vector3.Zero(),
            rl.Color.Red(),
            8.3,
            shader,
        ),
        create_light(
            3,
            LIGHT_POINT,
            rl.Vector3(1.0, 1.0, -2.0),
            rl.Vector3.Zero(),
            rl.Color.Blue(),
            2.0,
            shader,
        ),
    ]

    rl.SetTargetFPS(60)

    while not rl.WindowShouldClose():
        camera.Update(rl.CameraMode.CAMERA_ORBITAL)

        cameraPos = camera.GetPosition()
        rl.SetShaderValue(
            shader,
            shader.GetLocation("viewPos"),
            [cameraPos.x, cameraPos.y, cameraPos.z],
            rl.ShaderUniformDataType.SHADER_UNIFORM_VEC3,
        )

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_ONE):
            lights[2].enabled = not lights[2].enabled
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_TWO):
            lights[1].enabled = not lights[1].enabled
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_THREE):
            lights[3].enabled = not lights[3].enabled
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_FOUR):
            lights[0].enabled = not lights[0].enabled

        for light in lights:
            update_light(shader, light)

        rl.BeginDrawing()
        rl.ClearBackground(rl.Color.Black())

        rl.BeginMode3D(camera)
        floor.Draw(rl.Vector3.Zero(), 5.0, rl.Color.White())
        car.Draw(rl.Vector3.Zero(), 0.005, rl.Color.White())

        for light in lights:
            lightColor = rl.Color(
                int(light.color[0] * 255),
                int(light.color[1] * 255),
                int(light.color[2] * 255),
                int(light.color[3] * 255),
            )
            if light.enabled:
                rl.DrawSphereEx(light.position, 0.2, 8, 8, lightColor)
            else:
                rl.DrawSphereWires(
                    light.position,
                    0.2,
                    8,
                    8,
                    rl.ColorAlpha(lightColor, 0.3),
                )
        rl.EndMode3D()

        rl.DrawText(
            "Toggle lights: [1][2][3][4]",
            10,
            40,
            20,
            rl.Color.LightGray(),
        )
        rl.DrawText(
            "(c) Old Rusty Car model by Renafox (https://skfb.ly/LxRy)",
            screenWidth - 320,
            screenHeight - 20,
            10,
            rl.Color.LightGray(),
        )
        rl.DrawFPS(10, 10)
        rl.EndDrawing()

    rl.CloseWindow()
    return 0


if __name__ == "__main__":
    main()
