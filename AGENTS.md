# AGENTS.md

Guidance for coding agents working on this repository.

## Project overview

This project provides Python bindings for **raylib + raygui + raylib-cpp**, generated with **Mirror Bridge**.

- Public import name: `raylib`
- Compiled extension module: top-level `_raylib`
- Extension is re-exported by `src/raylib/__init__.py`
- Distribution name: `raylib-mirrorbridge`
- License: `EPL-2.0` (`LICENSE`)

## Repository layout

- `src/raylib/__init__.py` — package shim that re-exports `_raylib`
- `src/raylib/__init__.pyi` — type stubs for the `raylib` package
- `src/raylib/py.typed` — PEP 561 marker
- `src/raylib_combined_python_binding.cpp` — combined generated Mirror Bridge binding source
- `src/raylib_graalpy_compat.cpp` — GraalPy compatibility shim for unimplemented `PyDescr_NewMethod`
- `mirror_bridge/` — Mirror Bridge submodule (reflection-based binding generator)
- `raylib/` — raylib submodule
- `raylib-cpp/` — raylib-cpp submodule
- `raylib/examples/audio/raygui.h` — authoritative raygui header; do **not** vendor/copy it
- `build_raylib.py` — CMake helper that builds static `libraylib.a`
- `build_raylib_library.sh` — developer wrapper around `build_raylib.py`
- `setup.py` / `pyproject.toml` / `MANIFEST.in` — setuptools packaging and sdist configuration
- `generated/` — **must not exist**; generated binding lives in `src/`
- `build/` — contains build outputs and historical generated artifacts; treat as build/scratch area, not source
- `gen_raylib_combined.sh`, `gen_raylib_combined.pypy.sh`, `gen_raylib_combined.graalpy.sh` — legacy manual compile helpers
- `dist/` — build artifacts, ignored/untracked; do not commit

## Build requirements

- A GCC-compatible compiler providing C++26 reflection:
  - `-std=c++26`
  - `-freflection`
  - `-fconstexpr-ops-limit=1000000000`
  - This has been tested with GCC 16.2.
- CMake >= 3.22
- Python development headers for the target interpreter
- Linux: X11 and OpenGL development headers/libraries (`libX11`, `libGL`)
- Python packaging: setuptools >= 77, wheel, cmake (declared in `pyproject.toml`)
- Initialize submodules if missing:
  ```sh
  git submodule update --init --recursive
  ```

## Build commands

### Build raylib static library only

```sh
./build_raylib_library.sh
```

This runs `build_raylib.py`, producing:

```text
raylib/build/raylib/libraylib.a
```

`build_raylib.py` accepts:

- `--source-dir`
- `--build-dir`
- `--jobs`
- `--clean`

### Build sdist

```sh
python3 -m build --sdist
```

In the current Debian environment, where system CMake is installed but there is no Python `cmake` distribution metadata:

```sh
python3 -m build --sdist --no-isolation --skip-dependency-check
```

The sdist includes raylib's CMake/source files and **builds raylib from source** when a wheel is built from it.

### Build a wheel from the sdist

```sh
python3 -m build --wheel --outdir wheelhouse dist/raylib_mirrorbridge-0.1.0.tar.gz
```

Or directly from the repo:

```sh
python3 -m build --wheel --no-isolation --skip-dependency-check
```

`setup.py` overrides `build_ext` to:

1. Build raylib out-of-tree under `<build_temp>/raylib-build`
2. Link the freshly built `libraylib.a`
3. Add the GraalPy shim and `-Wl,--wrap=PyDescr_NewMethod` only when running under GraalPy

### Install from sdist

```sh
python3 -m pip install dist/raylib_mirrorbridge-0.1.0.tar.gz
```

If using existing system build tools without build isolation:

```sh
python3 -m pip install --no-build-isolation dist/raylib_mirrorbridge-0.1.0.tar.gz
```

### Direct compile helper scripts

These compile directly without setuptools and write into `build/`:

```sh
./gen_raylib_combined.sh          # CPython, output build/_raylib.so
./gen_raylib_combined.pypy.sh     # PyPy, output build/_raylib.<pypy-suffix>
./gen_raylib_combined.graalpy.sh  # GraalPy, output build/_raylib.<graalpy-suffix>
```

They assume the raylib archive already exists at `raylib/build/raylib/libraylib.a`.

## Compile performance and memory

The combined binding is one enormous C++26 reflection translation unit.

- Compiling it takes roughly **5–6 minutes** on the current machine.
- Peak compiler memory is approximately **5.7 GiB**.
- Avoid running multiple binding compiles concurrently.
- Do not add `-g` or `-Wall` to the normal build: setuptools injects `-g -O2 -Wall`, so `setup.py` appends `-g0 -w` to suppress debug info and template warning noise. Without those overrides compilation is dramatically slower and uses much more memory.
- Only the `raylib` C library is built in parallel; the final C++ binding compile is single-threaded.

## Runtime targets

The extension is ABI-specific and must be built separately per runtime.

- CPython 3.14: `.cpython-314-...so`
- PyPy 3.12: `.pypy312-pp81-...so`
- GraalPy 3.13: `.graalpy253-313-native-...so`

GraalPy does not implement `PyDescr_NewMethod`. The build handles this by compiling `src/raylib_graalpy_compat.cpp` and linking with `-Wl,--wrap=PyDescr_NewMethod`. This skips only the optional `__reduce__`/`__setstate__` pickling descriptors.

## Testing

Smoke-test built wheels without requiring a display/window:

```sh
tmp=$(mktemp -d)
python3 -m zipfile -e dist/raylib_mirrorbridge-*.whl "$tmp"
(cd /tmp && PYTHONPATH="$tmp" python3 -c '
import raylib, _raylib
assert raylib.Color is _raylib.Color
print(len(dir(raylib)))
print(raylib.Fade(raylib.Color(255, 0, 0, 255), 0.5))
')
```

For PyPy/GraalPy, substitute `pypy3` or `graalpy` for `python3` and use the matching wheel.

Validate sdist contents before release:

- Must contain `src/raylib_combined_python_binding.cpp`
- Must contain `src/raylib_graalpy_compat.cpp`
- Must contain `raylib/examples/audio/raygui.h`
- Must contain raylib's `CMakeLists.txt`, `CMakeOptions.txt`, `README.md`, `LICENSE`, `cmake/`, and `src/`
- Must contain `build_raylib.py` and `LICENSE`
- Must **not** contain `generated/`, `raylib/build/`, `.git`, prebuilt `.a`, or `.so` files

## Important conventions and pitfalls

- Do **not** change the extension module name away from `_raylib`; `src/raylib/__init__.py` re-exports it as the public package.
- Do **not** copy or vendor `raygui.h`. It is resolved from `raylib/examples/audio/raygui.h` by `find_raygui_header()` in `build_raylib.py`.
- Do **not** move the combined binding back into `build/`; setuptools excludes `build/` from sdists.
- If adding files required for a source build, update `MANIFEST.in`.
- Keep `libraylib.a` before `-lX11 ... -lGL` in link order; `--as-needed` otherwise drops X11.
- `dist/`, `*.egg-info/`, `__pycache__/`, build temp directories, and `.so` files should not be committed.
- Do not modify git submodules unless the task explicitly requires it.
- Run `git diff --check` before committing.
