 Examples that could not be converted/run

 All three shader examples fail because the Python module is missing required
 API:

 1. shaders/shaders_texture_waves.py
     - Missing SetShaderValue / SetShaderValueV (skipped by Mirror Bridge due to
       pointer parameters).
     - Shader.SetValue only supports Matrix / Texture, not float/vec2.
     - Fragment-only Shader(0, fs) constructor is not exposed.

 2. shaders/shaders_basic_lighting.py
     - Missing SetShaderValue / SetShaderValueV for float/vec3/vec4/int uniforms.
     - Shader.SetValue lacks scalar/vector overloads.
     - Shader.locs location table is not exposed.

 3. shaders/shaders_basic_pbr.py
     - Same missing shader-uniform API as above.
     - Model.materials / Material.maps arrays are not accessible:
       Model.GetMaterials() returns a raw RMaterial with only shader and params,
       not map textures/colors.

 These files contain the conversion attempt and raise a clear NotImplementedError
 describing the missing API.

 Binding limitations worked around

 - FilePathList exposes only count, not dropped file paths — drag-and-drop file
   listing in core_drop_files.py and dynamic TTF replacement in
   text_font_filters.py are limited accordingly.
 - Rectangle.Draw(...) rejected arguments at runtime; used
   rl.DrawRectangleRec(...) instead, producing identical output.
 - Model.materials is not exposed; models_first_person_maze.py uses
   Material.SetTexture(...) + Model.SetMaterials(...), and its screenshot is
   pixel-identical to the C++ reference.
