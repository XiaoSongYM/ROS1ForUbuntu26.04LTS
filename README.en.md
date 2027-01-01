[中文](README.md) | [English](README.en.md) | [日本語](README.ja.md)

# ROS 1 Noetic: It Should Have Stayed Dead (Ubuntu 26.04)

ROS 1 is dead. Official support ended. Everyone moved on. We buried it.

Then we dragged its corpse onto **Ubuntu 26.04 LTS** — a system that never wanted it — and forced its heart to beat again.

It compiles. It runs. And when `roscore` answers back in the dark, do not let it learn your name.

## What This Is

A catkin workspace that force-builds **ROS 1 Noetic (desktop)** from source on **Ubuntu 26.04 LTS**. The build succeeded. The body lies in `install_isolated/`.

Modern systems cannot stomach a corpse this old. So we dug up its dead organs — **Python 3.8** and **CMake 3.16** — and transplanted them. They are still warm.

## Offerings (Prerequisites)

- OS: Ubuntu 26.04 LTS
- Python: **3.8.20** via pyenv, with `.venv` containing `setuptools==57.5`, `empy==3.3.4`, `PyQt5==5.15.2`, `numpy<2`, `opencv-python==4.10.0.84`
- CMake: **3.16.0** via cmvm

Every apt package and every cut made to `src/` is written in [`Processing.md`](Processing.md). Follow it to the letter. Compilers do not forgive improvisation.

## The Ritual (Build)

Activate `.venv`, then run from the repository root:

1. Carve out `boost_system` (Boost 1.90 devoured it long ago):
   ```bash
   python remove_boost_system.py
   ```
2. Prepare the sacrifices in `dependencies/` (exact chants in `Processing.md`):
   - `sip-4.19.25`: build and install into `.venv`.
   - `boost_1_90_0`: build `Boost.Python` 1.90.0 against Python 3.8 headers into `dependencies/build_libs` (no sudo).
3. Recite the build incantation:
   ```bash
   ./src/catkin/bin/catkin_make_isolated --install -DCMAKE_BUILD_TYPE=Release -DPYTHON_EXECUTABLE=$(which python) -DSETUPTOOLS_DEB_LAYOUT=OFF
   ```

## Let It Out

```bash
source install_isolated/setup.bash
roscore
```

If it answers... whatever you do, don't look behind the terminal.

## What Lies Beneath

- `Processing.md`: every error, every stitch, the grimoire keeping it alive.
- `src/`: mutilated ROS sources (CMake forced onto the venv Python, newer log4cxx sewn into rosconsole, etc.).
- `dependencies/`: source of the recompiled victims (`sip-4.19.25`, `boost_1_90_0`) and their remains in `build_libs/`.
- `remove_boost_system.py`: the knife that cuts `system` out of `find_package(Boost ...)`.
- `install_isolated/`: the reanimated body itself (install tree).
