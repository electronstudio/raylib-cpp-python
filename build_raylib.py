#!/usr/bin/env python3
"""Build the static raylib library used by the Python extension."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

CMAKE_OPTIONS = [
    "-DBUILD_EXAMPLES=OFF",
    "-DCUSTOMIZE_BUILD=ON",
    "-DSUPPORT_BUSY_WAIT_LOOP=OFF",
    "-DSUPPORT_CUSTOM_FRAME_CONTROL=OFF",
    "-DSUPPORT_FILEFORMAT_JPG=ON",
    "-DSUPPORT_FILEFORMAT_FLAC=ON",
    "-DWITH_PIC=ON",
    "-DBUILD_SHARED_LIBS=OFF",
    "-DCMAKE_BUILD_TYPE=Release",
]


def _cmake_options() -> list[str]:
    options = list(CMAKE_OPTIONS)
    if sys.platform == "darwin":
        # GCC's Objective-C/C frontend cannot parse the blocks syntax used by
        # Apple's SDK headers (e.g. Carbon/CoreGraphics), which GLFW's macOS
        # backend includes. Build the raylib static library with Apple Clang;
        # it is C/Objective-C code and links cleanly with the GCC-built
        # binding extension.
        options.extend([
            "-DCMAKE_C_COMPILER=/usr/bin/clang",
            "-DCMAKE_CXX_COMPILER=/usr/bin/clang++",
            "-DCMAKE_OBJC_COMPILER=/usr/bin/clang",
        ])
        deployment_target = os.environ.get("MACOSX_DEPLOYMENT_TARGET")
        if deployment_target:
            options.append(f"-DCMAKE_OSX_DEPLOYMENT_TARGET={deployment_target}")
    elif sys.platform == "win32":
        # Build with the MSYS2 UCRT64 MinGW-w64 GCC toolchain so raylib and
        # the reflection-compiled extension use the same ABI. Force Ninja
        # rather than letting CMake pick a Visual Studio generator (MSVC
        # cannot compile the binding).
        c_compiler = os.environ.get("CC", "gcc")
        cxx_compiler = os.environ.get("CXX", "g++")
        for tool in (c_compiler, cxx_compiler, "ninja"):
            if shutil.which(tool) is None:
                raise RuntimeError(
                    f"{tool} was not found on PATH; install an MSYS2 UCRT64 "
                    "GCC 16 toolchain (including Ninja) and run from its shell"
                )
        options.extend([
            "-G",
            "Ninja",
            f"-DCMAKE_C_COMPILER={c_compiler}",
            f"-DCMAKE_CXX_COMPILER={cxx_compiler}",
            "-DUSE_EXTERNAL_GLFW=OFF",
        ])
    return options


def find_raygui_header(raylib_dir: Path | str = ROOT / "raylib") -> Path:
    """Return raylib's bundled raygui header."""
    header = Path(raylib_dir) / "examples" / "audio" / "raygui.h"
    if not header.is_file():
        raise RuntimeError(
            f"raygui header not found in raylib tree: expected {header}"
        )
    return header


def _cmake_command() -> str:
    cmake = shutil.which("cmake")
    if cmake is None:
        raise RuntimeError(
            "cmake was not found on PATH; install CMake or add the "
            "'cmake' Python build dependency"
        )
    return cmake


def build_raylib(
    source_dir: Path | str = ROOT / "raylib",
    build_dir: Path | str = ROOT / "raylib" / "build",
    *,
    jobs: int | None = None,
    clean: bool = False,
) -> Path:
    """Configure and build raylib, returning the path to the static library."""
    source_dir = Path(source_dir).resolve()
    build_dir = Path(build_dir).resolve()

    if not (source_dir / "CMakeLists.txt").is_file():
        raise RuntimeError(f"raylib source tree not found at {source_dir}")

    if clean and build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir(parents=True, exist_ok=True)

    cmake = _cmake_command()
    configure_cmd = [
        cmake,
        "-S",
        str(source_dir),
        "-B",
        str(build_dir),
        *_cmake_options(),
    ]
    subprocess.run(configure_cmd, check=True)

    build_cmd = [
        cmake,
        "--build",
        str(build_dir),
        "--target",
        "raylib",
        "--config",
        "Release",
        "--parallel",
    ]
    if jobs is not None and jobs > 0:
        build_cmd.append(str(jobs))
    subprocess.run(build_cmd, check=True)

    candidates = [
        build_dir / "raylib" / "libraylib.a",
        build_dir / "raylib" / "raylib.lib",
        build_dir / "raylib" / "libraylib.lib",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate

    matches = sorted(
        path
        for path in build_dir.rglob("*")
        if path.is_file() and path.name in {"libraylib.a", "raylib.lib", "libraylib.lib"}
    )
    if not matches:
        raise RuntimeError(f"raylib built but no static library found under {build_dir}")
    return matches[0]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=ROOT / "raylib",
        help="raylib source directory (default: %(default)s)",
    )
    parser.add_argument(
        "--build-dir",
        type=Path,
        default=ROOT / "raylib" / "build",
        help="out-of-tree CMake build directory (default: %(default)s)",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=None,
        help="parallel build jobs passed to CMake",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="delete the build directory before configuring",
    )
    args = parser.parse_args(argv)
    try:
        library = build_raylib(
            args.source_dir,
            args.build_dir,
            jobs=args.jobs,
            clean=args.clean,
        )
    except subprocess.CalledProcessError as exc:
        print(f"raylib build failed with exit code {exc.returncode}", file=sys.stderr)
        return exc.returncode or 1
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(library)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
