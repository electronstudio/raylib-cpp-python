import os
import shutil
import subprocess
import sys
import sysconfig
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
IS_WINDOWS = sys.platform == "win32"
MACOSX_DEPLOYMENT_TARGET = os.environ.get("MACOSX_DEPLOYMENT_TARGET")

compile_args = [
    "-std=c++26",
    "-freflection",
    "-fconstexpr-ops-limit=1000000000",
    "-DRAYGUI_IMPLEMENTATION=1",
    "-DRLCPP_NODISCARD=",
    "-DRLCPPAPI=static",
    "-Wno-deprecated-declarations",
    "-O3",
    "-DNDEBUG",
    # Override Python's default build flags (-g -O2 -Wall):
    # debug info and thousands of template warnings make the huge
    # reflection-generated translation unit far slower and hungrier.
    "-g0",
    "-w",
]

if not IS_WINDOWS:
    compile_args.extend([
        "-fvisibility=hidden",
        "-fvisibility-inlines-hidden",
    ])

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
elif IS_WINDOWS:
    compile_args.extend([
        # Official CPython on Windows is a 64-bit MSVC build. MinGW needs
        # MS_WIN64 explicitly so the CPython headers select the same layout.
        "-DMS_WIN64",
    ])
    link_args = [
        "-g0",
        # Statically link the GCC runtime so the wheel does not require
        # MSYS2's libstdc++/libgcc/libwinpthread DLLs on the target machine.
        "-static-libstdc++",
        "-static-libgcc",
        # libstdc++.a references winpthread symbols, so list both explicitly
        # in dependency order before the driver's implicit -lstdc++ is added.
        "-Wl,-Bstatic",
        "-lstdc++",
        "-lwinpthread",
        "-Wl,-Bdynamic",
        # raylib/GLFW (Win32 backend), miniaudio (WinMM), and OpenGL.
        "-lwinmm",
        "-lopengl32",
        "-lgdi32",
        "-luser32",
        "-lshell32",
    ]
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


def _is_raylib_archive(arg) -> bool:
    return Path(str(arg)).name in {
        "libraylib.a",
        "raylib.lib",
        "libraylib.lib",
    }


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

    def _windows_python_include_dir(self) -> Path:
        candidates = []
        include = sysconfig.get_paths().get("include")
        if include:
            candidates.append(Path(include))
        candidates.extend([
            Path(sys.base_prefix) / "include",
            Path(sys.prefix) / "include",
        ])
        seen = set()
        for candidate in candidates:
            candidate = candidate.resolve()
            if candidate in seen:
                continue
            seen.add(candidate)
            if (candidate / "Python.h").is_file():
                return candidate
        raise RuntimeError("Python.h not found in the target Python installation")

    def _windows_python_link_inputs(self) -> list[Path]:
        version = f"{sys.version_info.major}{sys.version_info.minor}"
        dll_name = f"python{version}.dll"

        directories = []
        roots = [sys.base_prefix, sys.prefix, str(Path(sys.executable).parent)]
        for root in roots:
            if not root:
                continue
            directories.append(Path(root))
        for var in ("BINDIR", "LIBDIR"):
            value = sysconfig.get_config_var(var)
            if value:
                directories.append(Path(value))

        seen = set()
        dlls = []
        for directory in directories:
            directory = directory.resolve()
            if directory in seen:
                continue
            seen.add(directory)
            dll = directory / dll_name
            if dll.is_file():
                dlls.append(dll)

        if not dlls:
            raise RuntimeError(
                f"could not find {dll_name} near the target Python installation; "
                "MinGW GCC must link directly against the official Python DLL"
            )
        return dlls

    def _build_windows_extension(self, ext, build_temp: Path) -> None:
        cxx = os.environ.get("CXX") or "g++"
        if shutil.which(cxx) is None:
            raise RuntimeError(
                f"C++ compiler {cxx!r} was not found on PATH; install an "
                "MSYS2 UCRT64 GCC 16 toolchain and run from its shell"
            )

        include_dirs = [
            self._windows_python_include_dir(),
            *(Path(directory).resolve() for directory in ext.include_dirs),
        ]
        include_flags = [f"-I{directory.as_posix()}" for directory in include_dirs]

        object_dir = Path(build_temp) / "windows-obj"
        object_dir.mkdir(parents=True, exist_ok=True)
        objects = []
        for source in ext.sources:
            source = Path(source).resolve()
            obj = object_dir / f"{source.stem}.o"
            compile_cmd = [
                cxx,
                "-c",
                source.as_posix(),
                "-o",
                obj.as_posix(),
                *[str(arg) for arg in ext.extra_compile_args],
                *include_flags,
            ]
            subprocess.run(compile_cmd, check=True)
            objects.append(obj)

        output = Path(self.get_ext_fullpath(ext.name))
        output.parent.mkdir(parents=True, exist_ok=True)
        raylib_library = Path(self._raylib_library).resolve().as_posix()
        link_inputs = self._windows_python_link_inputs()

        last_error = None
        for python_input in link_inputs:
            link_cmd = [
                cxx,
                "-shared",
                *(obj.as_posix() for obj in objects),
                raylib_library,
                python_input.as_posix(),
                *[str(arg) for arg in ext.extra_link_args],
                "-o",
                output.as_posix(),
            ]
            try:
                subprocess.run(link_cmd, check=True)
                return
            except subprocess.CalledProcessError as exc:
                last_error = exc
                print(
                    f"warning: linking against {python_input} failed; trying "
                    "the next Python DLL candidate",
                    file=sys.stderr,
                )

        raise RuntimeError(
            "failed to link Windows extension against the Python DLL"
        ) from last_error

    def _run_windows(self) -> None:
        build_temp = Path(self.build_temp).resolve()
        build_temp.mkdir(parents=True, exist_ok=True)
        old_inplace, self.inplace = self.inplace, False
        try:
            for ext in self.extensions:
                self._build_windows_extension(ext, build_temp)
        finally:
            self.inplace = old_inplace
        if old_inplace:
            self.copy_extensions_to_source()

    def run(self):
        build_dir = Path(self.build_temp).resolve() / "raylib-build"
        libraylib = build_raylib(ROOT / "raylib", build_dir)
        self._raylib_library = libraylib
        if IS_WINDOWS:
            self._run_windows()
            return

        for ext in self.extensions:
            ext.extra_link_args = [
                str(libraylib),
                *(arg for arg in ext.extra_link_args if not _is_raylib_archive(arg)),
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
