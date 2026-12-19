#!/bin/sh
# 
mkdir -p raygui_headers
rm -rf raygui_headers/*
cp raylib/examples/audio/raygui.h raygui_headers

./mirror_bridge/tools/mirror_bridge generate raygui_headers --module raygui \
--lang python -v -k \
--link-args "-lm -lpthread -lrt -ldl -lpthread -latomic -lX11 -lGL raylib/build/raylib/libraylib.a  -DRAYGUI_IMPLEMENTATION=1" \
-I $PWD/raylib/src --no-verify  --stubs

