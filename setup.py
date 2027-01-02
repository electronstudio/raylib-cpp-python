import os
import sys
from pathlib import Path

from setuptools import Extension, setup
from setuptools.command.build_ext import build_ext as _build_ext
from setuptools.command.sdist import sdist as _sdist

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from build_raylib import build_raylib, find_raygui_header

RAYGUI_INCLUDE_DIR = find_raygui_header(ROOT / "raylib").parent
IS_GRAALPY = sys.implementation.name == "graalpy"
IS_MACOS = sys.platform == "darwin"
MACOSX_DEPLOYMENT_TARGET = os.environ.get("MACOSX_DEPLOYMENT_TARGET")

compile_args = [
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
]

if IS_MACOS:
    compile_args.extend([
        "-fPIC",
        "-DGL_SILENCE_DEPRECATION",
    ])
    if MACOSX_DEPLOYMENT_TARGET:
        compile_args.append(f"-mmacosx-version-min={MACOSX_DEPLOYMENT_TARGET}")
    link_args = [
        "-g0",
        # Statically link the GCC runtime so the wheel does not require
        # Homebrew's libstdc++/libgcc on the target machine.
        "-static-libstdc++",
        "-static-libgcc",
        "-Wl,-undefined,dynamic_lookup",
        # raylib/GLFW (Cocoa backend), miniaudio (CoreAudio), and OpenGL.
        "-framework", "Cocoa",
        "-framework", "IOKit",
        "-framework", "QuartzCore",
        "-framework", "OpenGL",
        "-framework", "CoreFoundation",
        "-framework", "CoreAudio",
        "-framework", "AudioToolbox",
        "-framework", "CoreVideo",
    ]
    if MACOSX_DEPLOYMENT_TARGET:
        link_args.insert(1, f"-mmacosx-version-min={MACOSX_DEPLOYMENT_TARGET}")
else:
    link_args = [
        # Statically link the GCC runtime so wheels built with GCC 16 do not
        # require a newer libstdc++/libgcc than the manylinux baseline.
        "-static-libstdc++",
        "-static-libgcc",
        "-Wl,--exclude-libs,ALL",
        "-L/usr/lib",
        "-lX11",
        "-lGL",
        "-ldl",
        "-lm",
        "-lpthread",
        "-lrt",
        "-latomic",
        "-g0",
    ]

raylib_extension = Extension(
    "_raylib",
    sources=["src/raylib_combined_python_binding.cpp"],
    include_dirs=[
        str(ROOT / "mirror_bridge"),
        str(ROOT / "raylib_cpp_headers"),
        str(ROOT / "raygui_headers"),
        str(RAYGUI_INCLUDE_DIR),
        str(ROOT),
        str(ROOT / "raylib/src"),
        str(ROOT / "raylib-cpp/include"),
    ],
    extra_compile_args=compile_args,
    extra_link_args=link_args,
    language="c++",
)

class BuildExt(_build_ext):
    def _strip_macos_universal_flags(self):
        # Official macOS Python builds are universal2 and put
        # "-arch arm64 -arch x86_64" into CFLAGS/LDFLAGS. Homebrew GCC only
        # targets the host architecture, so remove those flags before building.
        compiler = getattr(self, "compiler", None)
        if compiler is None:
            return
        attrs = (
            "compiler",
            "compiler_so",
            "compiler_cxx",
            "compiler_so_cxx",
            "linker_so",
            "linker_so_cxx",
            "linker_exe",
            "linker_exe_cxx",
        )
        for attr in attrs:
            args = getattr(compiler, attr, None)
            if not isinstance(args, list):
                continue
            cleaned = []
            skip_next = False
            for arg in args:
                if skip_next:
                    skip_next = False
                    continue
                if arg == "-arch":
                    skip_next = True
                    continue
                if arg.startswith("-arch") and len(arg) > len("-arch"):
                    continue
                if arg == "-dynamic":
                    continue
                cleaned.append(arg)
            setattr(compiler, attr, cleaned)

    def build_extensions(self):
        if IS_MACOS:
            self._strip_macos_universal_flags()
        super().build_extensions()

    def run(self):
        build_dir = Path(self.build_temp).resolve() / "raylib-build"
        libraylib = build_raylib(ROOT / "raylib", build_dir)
        for ext in self.extensions:
            ext.extra_link_args = [
                str(libraylib),
                *(arg for arg in ext.extra_link_args if not str(arg).endswith("libraylib.a")),
            ]
            if IS_GRAALPY:
                shim = "src/raylib_graalpy_compat.cpp"
                if shim not in ext.sources:
                    ext.sources.append(shim)
                if "-Wl,--wrap=PyDescr_NewMethod" not in ext.extra_link_args:
                    ext.extra_link_args.append("-Wl,--wrap=PyDescr_NewMethod")
        super().run()


class Sdist(_sdist):
    def make_release_tree(self, base_dir, files):
        # setuptools always appends egg-info/SOURCES.txt to the sdist file list;
        # omit generated egg-info from released source archives.
        files = [
            filename
            for filename in files
            if not any(part.endswith(".egg-info") for part in Path(filename).parts)
        ]
        super().make_release_tree(base_dir, files)


setup(
    ext_modules=[raylib_extension],
    cmdclass={"build_ext": BuildExt, "sdist": Sdist},
)
