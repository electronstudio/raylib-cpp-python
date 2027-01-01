#!/bin/sh

# echo "Generating raylib_combined_python_binding.cpp needs too much RAM, has to be done manually before you run this :-("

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
    -I/usr/include/python3.14 \
    ./build/raylib_combined_python_binding.cpp \
    raylib/build/raylib/libraylib.a \
    -o ./build/raylib.so  \
    -L/usr/lib -lX11 -lGL \
    -ldl -lm -lpthread -lrt -latomic
