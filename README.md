[中文](README.md) | [English](README.en.md) | [日本語](README.ja.md)

# ROS 1 Noetic：亡者苏生于 Ubuntu 26.04

它早就死了。官方支持早已终结，ROS 1 的尸体却被拖进了不属于它的 Ubuntu 26.04 LTS——而且，编译成功了。

深夜运行 `roscore` 时，如果终端深处传来不属于这个版本的低语，不要回头。

## 这是什么

把 ROS 1 Noetic（desktop）从源码强行编译在 Ubuntu 26.04 LTS 上的工作空间。已编译成功，产物在 `install_isolated/`。

新系统容不下旧亡灵，所以这里的秘诀是：把旧时代的工具链从坟里刨出来喂给它。

## 祭品（环境要求）

- 系统：Ubuntu 26.04 LTS
- Python：pyenv 安装的 **3.8.20**，配合仓库内 `.venv`（其中需有 `setuptools==57.5`、`empy==3.3.4`、`PyQt5==5.15.2`、`numpy<2`、`opencv-python==4.10.0.84`）
- CMake：cmvm 安装的 **3.16.0**

所需的 apt 系统库和每一处源码缝合细节，都写在 [`Processing.md`](Processing.md) 里。照做，别让编译器替你尖叫。

## 复活仪式（编译）

激活 `.venv` 后，在仓库根目录执行：

1. 剜除 `boost_system`（Boost 1.90 早已将它吞噬）：
   ```bash
   python remove_boost_system.py
   ```
2. 重铸依赖（源码在 `dependencies/`，具体命令见 `Processing.md`）：
   - `sip-4.19.25`：编译并装进 `.venv`。
   - `boost_1_90_0`：用 Python 3.8 头文件编译 `Boost.Python` 1.90.0 到 `dependencies/build_libs`（无需 sudo）。
3. 念动构建咒文：
   ```bash
   ./src/catkin/bin/catkin_make_isolated --install -DCMAKE_BUILD_TYPE=Release -DPYTHON_EXECUTABLE=$(which python) -DSETUPTOOLS_DEB_LAYOUT=OFF
   ```

## 唤醒它

```bash
source install_isolated/setup.bash
roscore
```

如果它回应了你——自求多福。

## 墓室结构

- `Processing.md`：完整适配记录与报错解法。黑暗中的唯一火把。
- `src/`：被动过手脚的 ROS 源码（多处 CMake 强制优先使用 venv 的 Python，适配新版 log4cxx 等）。
- `dependencies/`：重新编译的依赖源码（`sip-4.19.25`、`boost_1_90_0`）及编译产物 `build_libs/`。
- `remove_boost_system.py`：批量从 `CMakeLists.txt` 的 `find_package(Boost ...)` 中剜掉 `system` 的刀。
- `install_isolated/`：复活后的躯体（安装产物）。
