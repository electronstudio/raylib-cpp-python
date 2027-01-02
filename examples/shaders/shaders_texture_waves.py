"""Python conversion of raylib-cpp/examples/shaders/shaders_texture_waves.cpp.

Cannot run with the current module: setting float/vec2 shader uniforms requires
``SetShaderValue``/``SetShaderValueV`` (not exposed; Mirror Bridge skipped them
due to pointer parameters) or a scalar/vector ``Shader.SetValue`` overload
(only Matrix and Texture overloads exist). The C++ ``Shader(0, fs)``
fragment-only shader constructor is also not exposed by the binding.
"""

import raylib as rl


def main():
    if not hasattr(rl, "SetShaderValue"):
        raise NotImplementedError(
            "Cannot convert/run shaders_texture_waves.py: raylib Python module is "
            "missing SetShaderValue/SetShaderValueV and scalar/vector Shader.SetValue, "
            "and the fragment-only Shader(0, fs) constructor is not exposed."
        )

    screenWidth = 800
    screenHeight = 450

    window = rl.Window(
        screenWidth,
        screenHeight,
        "raylib-cpp [shaders] example - texture waves",
    )

    texture = rl.Texture()
    texture.Load("resources/space.png")

    GLSL_VERSION = 330
    shader = rl.ShaderUnmanaged(
        "",
        f"resources/shaders/glsl{GLSL_VERSION}/wave.fs",
    )

    secondsLoc = shader.GetLocation("secondes")
    freqXLoc = shader.GetLocation("freqX")
    freqYLoc = shader.GetLocation("freqY")
    ampXLoc = shader.GetLocation("ampX")
    ampYLoc = shader.GetLocation("ampY")
    speedXLoc = shader.GetLocation("speedX")
    speedYLoc = shader.GetLocation("speedY")

    freqX = 25.0
    freqY = 25.0
    ampX = 5.0
    ampY = 5.0
    speedX = 8.0
    speedY = 8.0

    shader.SetValue(
        shader.GetLocation("size"),
        [float(window.GetWidth()), float(window.GetHeight())],
        rl.ShaderUniformDataType.SHADER_UNIFORM_VEC2,
    )
    shader.SetValue(freqXLoc, freqX, rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT)
    shader.SetValue(freqYLoc, freqY, rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT)
    shader.SetValue(ampXLoc, ampX, rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT)
    shader.SetValue(ampYLoc, ampY, rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT)
    shader.SetValue(speedXLoc, speedX, rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT)
    shader.SetValue(speedYLoc, speedY, rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT)

    seconds = 0.0

    window.SetTargetFPS(60)

    while not window.ShouldClose():
        seconds += rl.GetFrameTime()
        shader.SetValue(
            secondsLoc,
            seconds,
            rl.ShaderUniformDataType.SHADER_UNIFORM_FLOAT,
        )

        rl.BeginDrawing()
        rl.ClearBackground(rl.Color.RayWhite())

        shader.BeginMode()
        texture.Draw(0, 0, rl.Color.White())
        texture.Draw(texture.GetWidth(), 0, rl.Color.White())
        shader.EndMode()

        rl.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
