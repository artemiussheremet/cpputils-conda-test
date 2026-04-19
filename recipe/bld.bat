@echo on

cmake -B build -S . -G "Ninja" ^
    -DCMAKE_BUILD_TYPE=Release ^
    -DCMAKE_INSTALL_PREFIX=%PREFIX% ^
    -DCMAKE_PREFIX_PATH=%PREFIX% ^
    -DCMAKE_INSTALL_LIBDIR=lib ^
    -DCMAKE_INSTALL_BINDIR=bin ^
    -DCMAKE_INSTALL_INCLUDEDIR=include

cmake --build build --config Release
cmake --install build --config Release