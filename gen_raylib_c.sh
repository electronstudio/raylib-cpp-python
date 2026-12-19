#!/bin/sh

cd raylib
mkdir -p build
cd build
rm -rf *
cmake -DBUILD_EXAMPLES=OFF -DCUSTOMIZE_BUILD=ON -DSUPPORT_BUSY_WAIT_LOOP=OFF \
-DSUPPORT_CUSTOM_FRAME_CONTROL=OFF -DSUPPORT_FILEFORMAT_JPG=ON -DSUPPORT_FILEFORMAT_FLAC=ON \
-DWITH_PIC=ON -DCMAKE_BUILD_TYPE=Release ..
make -j4
cd ../..

mkdir -p raylib_headers
rm -rf raylib_headers/*
cp raylib/src/raylib.h raylib/src/raymath.h raylib/src/rlgl.h raylib_headers/

./mirror_bridge/tools/mirror_bridge generate raylib_headers --module raylib_c --lang python \
-v -k \
--link-args "-lm -lpthread -lrt -ldl -lpthread -latomic -lX11 -lGL raylib/build/raylib/libraylib.a" \
--stubs
