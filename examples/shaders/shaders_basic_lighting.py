"""Python conversion of raylib-cpp/examples/shaders/shaders_basic_lighting.cpp.

This example cannot run with the current Python module because the binding does
not expose the required shader uniform API:

* ``SetShaderValue`` and ``SetShaderValueV`` were skipped by Mirror Bridge
  (pointer parameters have no converter).
* ``Shader.SetValue`` only accepts ``Matrix`` or ``Texture`` overloads, not
  float/vec3/vec4/int arrays.
* ``Shader.locs`` is not exposed, so the SHADER_LOC_* location table cannot be
  populated.

The conversion below mirrors the C++ source but raises a clear error before
hitting the missing API.
"""

import raylib as rl

MAX_LIGHTS = 4
LIGHT_DIRECTIONAL = 0
LIGHT_POINT = 1


class Light:
    def __init__(self):
        self.type = 0
        self.enabled = True
        self.position = rl.Vector3()
        self.target = rl.Vector3()
        self.color = rl.Color.White()
        self.attenuation = 0.0
        self.enabledLoc = -1
        self.typeLoc = -1
        self.positionLoc = -1
        self.targetLoc = -1
        self.colorLoc = -1
        self.attenuationLoc = -1


def create_light(light_type, position, target, color, shader, lights_count):
    light = Light()
    if lights_count < MAX_LIGHTS:
        light.enabled = True
        light.type = light_type
        light.position = position
        light.target = target
        light.color = color

        light.enabledLoc = shader.GetLocation(f"lights[{lights_count}].enabled")
        light.typeLoc = shader.GetLocation(f"lights[{lights_count}].type")
        light.positionLoc = shader.GetLocation(f"lights[{lights_count}].position")
        light.targetLoc = shader.GetLocation(f"lights[{lights_count}].target")
        light.colorLoc = shader.GetLocation(f"lights[{lights_count}].color")

        update_light_values(shader, light)
        lights_count += 1

    return light, lights_count


def update_light_values(shader, light):
    rl.SetShaderValue(
        shader,
        light.enabledLoc,
        1 if light.enabled else 0,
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
        [
            light.color.GetR() / 255.0,
            light.color.GetG() / 255.0,
            light.color.GetB() / 255.0,
            light.color.GetA() / 255.0,
        ],
        rl.ShaderUniformDataType.SHADER_UNIFORM_VEC4,
    )


def main():
    if not hasattr(rl, "SetShaderValue"):
        raise NotImplementedError(
            "Cannot convert/run shaders_basic_lighting.py: raylib Python module is "
            "missing SetShaderValue and SetShaderValueV (skipped by Mirror Bridge), "
            "and Shader.SetValue only supports Matrix/Texture; Shader.locs is also "
            "not exposed."
        )

    screenWidth = 800
    screenHeight = 450

    rl.SetConfigFlags(int(rl.ConfigFlags.FLAG_MSAA_4X_HINT))
    rl.InitWindow(screenWidth, screenHeight, "raylib [shaders] example - basic lighting")

    camera = rl.Camera3D()
    camera.SetPosition(rl.Vector3(2.0, 4.0, 6.0))
    camera.SetTarget(rl.Vector3(0.0, 0.5, 0.0))
    camera.SetUp(rl.Vector3(0.0, 1.0, 0.0))
    camera.SetFovy(45.0)
    camera.SetProjection(rl.CameraProjection.CAMERA_PERSPECTIVE)

    GLSL_VERSION = 330
    shader = rl.ShaderUnmanaged(
        f"resources/shaders/glsl{GLSL_VERSION}/lighting.vs",
        f"resources/shaders/glsl{GLSL_VERSION}/lighting.fs",
    )

    # Missing API: shader.locs[SHADER_LOC_VECTOR_VIEW] = shader.GetLocation("viewPos")
    ambientLoc = shader.GetLocation("ambient")
    rl.SetShaderValue(
        shader,
        ambientLoc,
        [0.1, 0.1, 0.1, 1.0],
        rl.ShaderUniformDataType.SHADER_UNIFORM_VEC4,
    )

    lights = []
    lights_count = 0
    for light_type, pos, col in [
        (LIGHT_POINT, rl.Vector3(-2.0, 1.0, -2.0), rl.Color.Yellow()),
        (LIGHT_POINT, rl.Vector3(2.0, 1.0, 2.0), rl.Color.Red()),
        (LIGHT_POINT, rl.Vector3(-2.0, 1.0, 2.0), rl.Color.Green()),
        (LIGHT_POINT, rl.Vector3(2.0, 1.0, -2.0), rl.Color.Blue()),
    ]:
        light, lights_count = create_light(
            light_type,
            pos,
            rl.Vector3.Zero(),
            col,
            shader,
            lights_count,
        )
        lights.append(light)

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

        if rl.IsKeyPressed(rl.KeyboardKey.KEY_Y):
            lights[0].enabled = not lights[0].enabled
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_R):
            lights[1].enabled = not lights[1].enabled
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_G):
            lights[2].enabled = not lights[2].enabled
        if rl.IsKeyPressed(rl.KeyboardKey.KEY_B):
            lights[3].enabled = not lights[3].enabled

        for light in lights:
            update_light_values(shader, light)

        rl.BeginDrawing()
        rl.ClearBackground(rl.Color.RayWhite())
        rl.BeginMode3D(camera)
        shader.BeginMode()

        rl.DrawPlane(rl.Vector3.Zero(), rl.Vector2(10.0, 10.0), rl.Color.White())
        rl.DrawCube(rl.Vector3.Zero(), 2.0, 4.0, 2.0, rl.Color.White())

        shader.EndMode()

        for light in lights:
            if light.enabled:
                rl.DrawSphereEx(light.position, 0.2, 8, 8, light.color)
            else:
                rl.DrawSphereWires(
                    light.position,
                    0.2,
                    8,
                    8,
                    rl.ColorAlpha(light.color, 0.3),
                )

        rl.DrawGrid(10, 1.0)
        rl.EndMode3D()

        rl.DrawFPS(10, 10)
        rl.DrawText(
            "Use keys [Y][R][G][B] to toggle lights",
            10,
            40,
            20,
            rl.Color.DarkGray(),
        )
        rl.EndDrawing()

    rl.CloseWindow()
    return 0


if __name__ == "__main__":
    main()
