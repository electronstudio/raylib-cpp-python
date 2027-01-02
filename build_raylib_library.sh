#!/bin/sh

set -e
python3 ./build_raylib.py --source-dir ./raylib --build-dir ./raylib/build --clean "$@"
