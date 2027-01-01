#!/bin/sh

# echo "Generating raylib_combined_python_binding.cpp needs too much RAM, has to be done manually before you run this :-("

GRAALPY=${GRAALPY:-graalpy}
GRAALPY_INC=$("$GRAALPY" -c 'import sysconfig; print(sysconfig.get_paths()["include"])')
GRAALPY_EXT=$("$GRAALPY" -c 'import sysconfig; print(sysconfig.get_config_var("EXT_SUFFIX"))')

# GraalPy does not implement PyDescr_NewMethod. The only uses are the
# __reduce__/__setstate__ pickling descriptors; returning NULL makes
# mirror_bridge skip them while leaving the rest of the module usable.
GRAALPY_SHIM=$(mktemp "${TMPDIR:-/tmp}/graalpy_compat.XXXXXX.cpp")
trap 'rm -f "$GRAALPY_SHIM"' EXIT
cat >"$GRAALPY_SHIM" <<'CPP'
#include <Python.h>
extern "C" PyObject* __wrap_PyDescr_NewMethod(PyTypeObject*, PyMethodDef*) {
    return nullptr;
}
CPP

g++ -std=c++26 -freflection -fconstexpr-ops-limit=1000000000  \
    -I./mirror_bridge \
    -I./raylib_cpp_headers \
    -I./raygui_headers \
    -I./raylib/examples/audio \
    -I. \
    -DRAYGUI_IMPLEMENTATION=1 -DRLCPP_NODISCARD= -DRLCPPAPI=static   \
    -fPIC -shared -O3 -DNDEBUG     \
    -fvisibility=hidden -fvisibility-inlines-hidden       \
    -Wno-deprecated-declarations \
    -I./raylib/src \
    -I./raylib-cpp/include \
    -I"$GRAALPY_INC" \
    ./build/raylib_combined_python_binding.cpp "$GRAALPY_SHIM" \
    raylib/build/raylib/libraylib.a \
    -o "./build/raylib${GRAALPY_EXT}"  \
    -L/usr/lib -lX11 -lGL \
    -Wl,--wrap=PyDescr_NewMethod \
    -ldl -lm -lpthread -lrt -latomic
