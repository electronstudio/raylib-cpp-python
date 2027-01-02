from pathlib import Path

from setuptools import Extension, setup

ROOT = Path(__file__).parent

raylib_extension = Extension(
    "raylib",
    sources=["build/raylib_combined_python_binding.cpp"],
    include_dirs=[
        str(ROOT / "mirror_bridge"),
        str(ROOT / "raylib_cpp_headers"),
        str(ROOT / "raygui_headers"),
        str(ROOT / "raylib/examples/audio"),
        str(ROOT),
        str(ROOT / "raylib/src"),
        str(ROOT / "raylib-cpp/include"),
    ],
    extra_compile_args=[
        "-std=c++26",
        "-freflection",
        "-fconstexpr-ops-limit=1000000000",
        "-DRAYGUI_IMPLEMENTATION=1",
        "-DRLCPP_NODISCARD=",
        "-DRLCPPAPI=static",
        "-fvisibility=hidden",
        "-fvisibility-inlines-hidden",
        "-Wno-deprecated-declarations",
        "-O3",
        "-DNDEBUG",
        # Override Python's default build flags (-g -O2 -Wall):
        # debug info and thousands of template warnings make the huge
        # reflection-generated translation unit far slower and hungrier.
        "-g0",
        "-w",
    ],
    extra_link_args=[
        str(ROOT / "raylib/build/raylib/libraylib.a"),
        "-L/usr/lib",
        "-lX11",
        "-lGL",
        "-ldl",
        "-lm",
        "-lpthread",
        "-lrt",
        "-latomic",
        "-g0",
    ],
    language="c++",
)

setup(ext_modules=[raylib_extension])
