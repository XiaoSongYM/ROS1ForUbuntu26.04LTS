[中文](README.md) | [English](README.en.md) | [日本語](README.ja.md)

# ROS 1 Noetic 蘇生録 ― Ubuntu 26.04 にて、亡者は息をする

ROS 1 は死んだ。公式サポートは終わり、皆が忘れた。
なのに私たちは、その遺骸を **Ubuntu 26.04 LTS** という土地に運び、無理やり息を吹き込んだ。

コンパイルは通った。そして今夜も、どこかの端末の奥で `roscore` が起動している。
画面の向こうからノード名があなたの名前を呼んでも、絶対に振り返ってはいけない。

## これは何か

**ROS 1 Noetic（desktop）** を **Ubuntu 26.04 LTS** で強引にソースビルドした catkin ワークスペース。ビルドは成功済み。産物は `install_isolated/` に安置されている。

新しい OS は古い亡霊を受け付けない。だから墓を掘り返し、古い臓器（**Python 3.8** と **CMake 3.16**）を移植した。まだ温かい。

## 生贄（必要環境）

- OS：Ubuntu 26.04 LTS
- Python：pyenv の **3.8.20** と `.venv`（中身：`setuptools==57.5`、`empy==3.3.4`、`PyQt5==5.15.2`、`numpy<2`、`opencv-python==4.10.0.84`）
- CMake：cmvm の **3.16.0**

必要な apt パッケージと `src/` へのすべての手術記録は [`Processing.md`](Processing.md) にある。一字一句従うこと。手順を間違えた時、コンパイラがあなたの声で悲鳴を上げる。

## 蘇生の儀式（ビルド）

`.venv` を有効化し、リポジトリのルートで実行する。

1. `boost_system` を切り取る（Boost 1.90 にすでに喰われているため）：
   ```bash
   python remove_boost_system.py
   ```
2. `dependencies/` の生贄を調理する（詳しい呪文は `Processing.md`）：
   - `sip-4.19.25`：ビルドして `.venv` にインストールする。
   - `boost_1_90_0`：Python 3.8 のヘッダーで `Boost.Python` 1.90.0 を `dependencies/build_libs` にビルドする（sudo 不要）。
3. 召喚の呪文を唱える：
   ```bash
   ./src/catkin/bin/catkin_make_isolated --install -DCMAKE_BUILD_TYPE=Release -DPYTHON_EXECUTABLE=$(which python) -DSETUPTOOLS_DEB_LAYOUT=OFF
   ```

## 目覚めさせる

```bash
source install_isolated/setup.bash
roscore
```

応答が返ってきたら……そのまま席を立ち、後ろを見ずに部屋を出ること。

## 墓の中身

- `Processing.md`：すべてのエラーと修正の記録。これを失うと、もう誰も止められない。
- `src/`：改竄された ROS のソース群（CMake が venv の Python を強制的に使うよう書き換え、log4cxx も新しいものに縫い付けてある）。
- `dependencies/`：再コンパイルした依存のソース（`sip-4.19.25`、`boost_1_90_0`）と、その残骸 `build_libs/`。
- `remove_boost_system.py`：`find_package(Boost ...)` から `system` を切り出すための刃。
- `install_isolated/`：蘇った本体（インストール先）。
