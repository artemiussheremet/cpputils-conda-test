cmake_minimum_required(VERSION 3.22)
project(cpputils_test LANGUAGES CXX)

if(DEFINED ENV{CONDA_PREFIX})
    set(CMAKE_PREFIX_PATH "$ENV{CONDA_PREFIX}/Lib" CACHE PATH "Conda prefix")
    message(STATUS "Using Conda environment: $ENV{CONDA_PREFIX}")
else()
    message(WARNING "CONDA_PREFIX not detected. You may need to set CMAKE_PREFIX_PATH manually.")
endif()

find_package(cpputils REQUIRED CONFIG)

add_executable(cpputils_test main.cpp)

target_link_libraries(cpputils_test PRIVATE cpputils::cpputils)

target_compile_features(cpputils_test PRIVATE cxx_std_20)

message(STATUS "cpputils found at: ${cpputils_DIR}")