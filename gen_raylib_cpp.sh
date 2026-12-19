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

mkdir -p raylib_cpp_headers
rm -rf raylib_cpp_headers/*
cd raylib-cpp/include
cp AudioDevice.hpp AudioStream.hpp AudioStreamUnmanaged.hpp AutomationEventList.hpp BoundingBox.hpp \
Camera2D.hpp Camera3D.hpp Color.hpp FileData.hpp FileText.hpp Font.hpp FontUnmanaged.hpp Gamepad.hpp \
Image.hpp Material.hpp MaterialUnmanaged.hpp Matrix.hpp Mesh.hpp MeshUnmanaged.hpp Model.hpp \
ModelAnimation.hpp ModelUnmanaged.hpp Music.hpp MusicUnmanaged.hpp Ray.hpp RayCollision.hpp \
RaylibException.hpp Rectangle.hpp RenderTexture.hpp RenderTextureUnmanaged.hpp Shader.hpp \
ShaderUnmanaged.hpp Sound.hpp SoundUnmanaged.hpp Text.hpp Texture.hpp TextureUnmanaged.hpp \
Vector2.hpp Vector3.hpp Vector4.hpp VrStereoConfig.hpp Wave.hpp WaveUnmanaged.hpp Window.hpp \
../../raylib_cpp_headers
cd ../..

echo "This needs LOADSA RAM!"

./mirror_bridge/tools/mirror_bridge generate raylib_cpp_headers/ \
  --module raylib_cpp --lang python -v -k \
  --link-args "-lm -lpthread -lrt -ldl -lpthread -latomic -lX11 -lGL raylib/build/raylib/libraylib.a" \
  --stubs -I $PWD/raylib/src -I $PWD/raylib-cpp/include -D RLCPP_NODISCARD="" -D RLCPPAPI=static
