#!/bin/bash
# run once, inside a working copy of this folder
set -e
pip install --break-system-packages -q skia-python numpy pillow opencv-python-headless "rembg[cpu]" noise scipy mapbox_earcut uharfbuzz fonttools soundfile playwright onnxruntime shapely pyproj h5py pyshp 2>&1 | grep -i "^error" || true
command -v ffmpeg >/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg; }
command -v clang >/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq clang; }
V=$(clang -dumpversion | cut -d. -f1)
if ! ls /usr/lib/llvm-$V/lib/libomp.so >/dev/null 2>&1; then sudo apt-get update -qq || true; sudo apt-get install -y -qq libomp-$V-dev || sudo apt-get install -y -qq libomp-dev; fi
W=""; grep -q avx512f /proc/cpuinfo && W="-mprefer-vector-width=512"
clang -O3 -march=native $W -mno-gather -mno-scatter -ffast-math -fopenmp -shared -fPIC -fvisibility=hidden -o libeng.so engine.c -lm
clang -O3 -march=native -ffast-math -fopenmp -shared -fPIC -fvisibility=hidden -o libsculpt.so sculpt.c -lm
mkdir -p cache tex prev out/seg audio in; python3 -c "import core; print('engine ready')"
