Python binding for Raylib + RayGUI + RaylibCPP generated using Mirror Bridge.

Status: 90% complete but missing some functions because Mirror Bridge can't bind their types yet.

## Full generate/build

This needs at least 40GB of RAM.

```bash
./git submodule update --init --recursive
./build_raylib_library.sh
./gen_raylib_c.sh
./gen_raygui.sh
./gen_raylib_cpp.sh
```

The final step requires the generated cpp files be combined into one file, `build/raylib_combined_python_binding.cpp`.
I haven't been able to generate it from the sources with Mirror Bridge due to lack of RAM, so I did it by hand.

Then compile this file to create the Python library:

```bash
./gen_raylib_combined.sh
```

## Quick build

I'm shipping the generated cpp files in the repo, so you don't need to regenerate them.  Just compile

```bash
./git submodule update --init --recursive
./build_raylib_library.sh
./gen_raylib_combined.sh
```
