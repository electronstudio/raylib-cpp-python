Python binding for Raylib + RayGUI + RaylibCPP generated using [Mirror Bridge](https://github.com/mirror-bridge/mirror_bridge).

Status: 228 functions (out of 967) not bound because Mirror Bridge can't bind their types yet.

Performance: Better than CFFI on Python 3.14.  (Worse on Pypy3).

Works on Graalpy, where it is even faster!

Original Raylib structs have been renamed, e.g. Vector3 is the C++ class and RVector3
is the struct.

## Full generate/build

This needs at least 40GB of RAM.

```bash
git submodule update --init --recursive
./build_raylib_library.sh
./gen_raylib_c.sh
./gen_raygui.sh
./gen_raylib_cpp.sh
```

The final step requires the generated cpp files be combined into one file, `src/raylib_combined_python_binding.cpp`.
I haven't been able to generate it from the sources with Mirror Bridge due to lack of RAM, so I did it by hand.

Then compile this file to create the Python library:

```bash
./gen_raylib_combined.sh
```

## Quick build

I'm shipping the generated cpp files in the repo, so you don't need to regenerate them.  Just compile

```bash
git submodule update --init --recursive
./build_raylib_library.sh
./gen_raylib_combined.sh
```

## MBunny benchmark

Library | Language   | Binding             | mbunnies
------- | ---------- |-------------------- | ---- 
Raylib | C           |                     | 5.70
Raylib | Graalpy 25.3| raylib-mirrorbridge | 4.19
Raylib | Python 3.14 | raylib-mirrorbridge | 3.99
Raylib | Pypy 8.0    | raylib-python-cffi  | 3.45
Raylib | Python 3.14 | raylib-python-cffi  | 2.00
Raylib | Pypy 8.1    | raylib-mirrorbridge | 1.37

So Mirror Bridge seems to work much better than CFFI with standard Python, but much worse with Pypy!
