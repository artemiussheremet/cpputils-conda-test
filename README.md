# cpputils - conda package example

C++ library packaged for conda using CMake, relying on external dependencies (fmt, spdlog, nlohmann) as well as local (requires build)

# how to build locally
conda build recipe -c conda-forge

# install the package to test
conda install --use-local cpputils

# optional - test installed package with simple test program linked to the installed conda package/library
cd test
cmake -B build -S . -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
build\Release\cpputils_test.exe