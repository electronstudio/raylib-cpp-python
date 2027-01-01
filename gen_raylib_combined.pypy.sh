#!/bin/sh

# echo "Generating raylib_combined_python_binding.cpp needs too much RAM, has to be done manually before you run this :-("

PYPY=${PYPY:-pypy3}
PYPY_INC=$("$PYPY" -c 'import sysconfig; print(sysconfig.get_paths()["include"])')
PYPY_EXT=$("$PYPY" -c 'import sysconfig; print(sysconfig.get_config_var("EXT_SUFFIX"))')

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
    -I"$PYPY_INC" \
    ./build/raylib_combined_python_binding.cpp \
    raylib/build/raylib/libraylib.a \
    -o "./build/raylib${PYPY_EXT}"  \
    -L/usr/lib -lX11 -lGL \
    -ldl -lm -lpthread -lrt -latomic
