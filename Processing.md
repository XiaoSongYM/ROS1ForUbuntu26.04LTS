# Configure and Compile
```bash
./src/catkin/bin/catkin_make_isolated --install -DCMAKE_BUILD_TYPE=Release -DPYTHON_EXECUTABLE=$(which python) -DSETUPTOOLS_DEB_LAYOUT=OFF
```

## Python(pyenv + .venv)
3.8.20

## cmake(cmvm)
3.16.0

## setuptools
57.5

## error: option --install-layout not recognized
-DSETUPTOOLS_DEB_LAYOUT=OFF

## Remove system from Boost
```Error
CMake Error at /usr/lib/x86_64-linux-gnu/cmake/Boost-1.90.0/BoostConfig.cmake:141 (find_package):
  Could not find a package configuration file provided by "boost_system"
  (requested version 1.90.0) with any of the following names:

    boost_systemConfig.cmake
    boost_system-config.cmake

  Add the installation prefix of "boost_system" to CMAKE_PREFIX_PATH or set
  "boost_system_DIR" to a directory containing one of the above files.  If
  "boost_system" provides a separate development package or SDK, be sure it
  has been installed.
```

s.t.

```bash
python remove_boost_system.py
```

## Make sure filesystem exists
```Error
CMake Error at /usr/lib/x86_64-linux-gnu/cmake/Boost-1.90.0/BoostConfig.cmake:141 (find_package):
  Could not find a package configuration file provided by "boost_filesystem"
  (requested version 1.90.0) with any of the following names:

    boost_filesystemConfig.cmake
    boost_filesystem-config.cmake

  Add the installation prefix of "boost_filesystem" to CMAKE_PREFIX_PATH or
  set "boost_filesystem_DIR" to a directory containing one of the above
  files.  If "boost_filesystem" provides a separate development package or
  SDK, be sure it has been installed.
Call Stack (most recent call first):
  /usr/lib/x86_64-linux-gnu/cmake/Boost-1.90.0/BoostConfig.cmake:262 (boost_find_component)
  /home/imxs/.local/share/cmvm/versions/3.16.0/share/cmake-3.16/Modules/FindBoost.cmake:443 (find_package)
  CMakeLists.txt:12 (find_package)
```

s.t.

```bash
sudo apt install libboost-filesystem-dev
```

## console_bridge

```bash
sudo apt install libconsole-bridge-dev
```

## Poco

```bash
sudo apt install libpoco-dev
```

## rospack

I edited `src/rospack/CMakeLists.txt` and made it always use venv first.

Make sure TinyXML2 is fine!

```bash
sudo apt install libtinyxml2-dev
```

## rosconsole for utest and for newer version of log4cxx

```bash
sudo apt install liblog4cxx-dev
```

To activate the new version of liblog4cxx-dev,
I edited `src/rosconsole/src/rosconsole/impl/rosconsole_log4cxx.cpp`
to satisfy the compile need.

## qt_gui_cpp

I edited `src/qt_gui_core/qt_gui_cpp/CMakeLists.txt` and `src/qt_gui_core/qt_gui_cpp/src/qt_gui_cpp/CMakeLists.txt`, same as rospack, and made it always use venv first.

TinyXML is also needed

```bash
sudo apt install libtinyxml-dev
```

Qt5Widgets is also also needed

```bash
sudo apt install qtbase5-dev
```

## python_qt_binding

I edited `src/python_qt_binding/cmake/sip_helper.cmake`, same as rospack, and made it always use venv first.
PS: qt_gui_cpp_sip and rviz sip share it.

Make sure SIP (PyQt5) is in the venv!
But where does the sip go?
In `dependencies/sip-4.19.25`

```bash
cd dependencies/sip-4.19.25
python configure.py
make make -j$(nproc) && make install
```

Meanwhile, Also use PyQt5==5.15.2

```bash
pip install PyQt5==5.15.2
```

## roslz4

I edited `src/ros_comm/roslz4/CMakeLists.txt`, same as rospack, and made it always use venv first (Python bindings).

## std_msgs

Make sure empy is pinned to 3.3.4 in the venv!

```bash
pip install empy==3.3.4
```

## eigen_conversions

```bash
sudo apt install liborocos-kdl-dev
```

## urdf_parser_plugin

```bash
sudo apt install liburdfdom-headers-dev
```

## rosbag_storage

```bash
sudo apt install libgpgme-dev
```

## cv_bridge

I edited `src/vision_opencv/cv_bridge/CMakeLists.txt` and its `src/CMakeLists.txt`, same as rospack, and made it always use venv first.

Boost python is needed

```bash
sudo apt install libboost-python-dev
```

OpenCV is also needed

```bash
sudo apt install libopencv-dev
```

Also numpy
```bash
pip install numpy
```

Make sure Boost python matches the venv Python!
Let's Compile Boost.Python 1.90.0 (same version as system Boost) into `dependencies/build_libs`.

b2 reads Python settings from `project-config.jam` (jam is b2's config language).
The venv's `include/python3.8` only has sip.h, so rewrite its `using python` line
to point at the real pyenv headers. With the venv activated, from repo root:

```bash
cd dependencies/boost_1_90_0
./bootstrap.sh --with-python=$(which python)  # only if b2 doesn't exist yet
PY_INC=$(python -c "import sysconfig; print(sysconfig.get_path('include'))")
PY_LIB=$(python -c "import sysconfig; print(sysconfig.get_config_var('LIBDIR'))")
sed -i "s|using python : 3.8 :.*|using python : 3.8 : $(which python) : $PY_INC : $PY_LIB ;|" project-config.jam

# Build and install (no sudo):
./b2 -j28 --with-python link=shared variant=release \
  --build-dir=/tmp/boost-b2-build --prefix=../build_libs install
```

`--build-dir` is required: an earlier `sudo b2 install` left root-owned staging dirs in `bin.v2`, where config generation fails with Permission denied. No sudo needed.

Check: `ls ../build_libs/lib/libboost_python38.so*` and `../build_libs/lib/cmake/boost_python-1.90.0/boost_python-config.cmake` (must exist).

`CMakeLists.txt` points `Boost_DIR` (cache, FORCE) at `build_libs/lib/cmake/Boost-1.90.0`.
Delete `build_isolated/cv_bridge` before rebuilding — stale Boost targets persist across reconfigures.

cv2 is needed in the venv (keep numpy < 2); without it, import fails with a misleading `'Boost.Python.function' object has no attributes (assign to .__doc__)`:

```bash
pip install opencv-python==4.10.0.84
```

## tf2_py

I edited `src/geometry2/tf2_py/CMakeLists.txt`, same as rospack, and made it always use venv first.
It asked for Python 2 before!

## urdf

```bash
sudo apt install liburdfdom-dev liburdfdom-tools
```

## rviz

I edited `src/rviz/CMakeLists.txt`, same as rospack, and made it always use venv first.

```bash
sudo apt install libassimp-dev libogre-1.12-dev
```

yaml-cpp is also needed

```bash
sudo apt install libyaml-cpp-dev
```
