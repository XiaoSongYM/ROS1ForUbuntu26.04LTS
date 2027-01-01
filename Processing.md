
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