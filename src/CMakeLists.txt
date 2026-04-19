cmake_minimum_required(VERSION 3.22)
project(cpputils VERSION 1.0.0 LANGUAGES CXX)

find_package(fmt CONFIG REQUIRED)
find_package(spdlog CONFIG REQUIRED)
find_package(nlohmann_json CONFIG REQUIRED)

add_library(cpputils
    src/logger.cpp
    src/json_utils.cpp
)

target_include_directories(cpputils PUBLIC
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
    $<INSTALL_INTERFACE:include>
)

target_link_libraries(cpputils PUBLIC
    fmt::fmt
    spdlog::spdlog
    nlohmann_json::nlohmann_json
)

target_compile_features(cpputils PUBLIC cxx_std_20)

set_target_properties(cpputils PROPERTIES
    VERSION ${PROJECT_VERSION}
    SOVERSION ${PROJECT_VERSION_MAJOR}
    POSITION_INDEPENDENT_CODE ON
)

include(GNUInstallDirs)
include(CMakePackageConfigHelpers)

install(TARGETS cpputils
    EXPORT cpputilsTargets
    LIBRARY  DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE  DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME  DESTINATION ${CMAKE_INSTALL_BINDIR}
)

install(DIRECTORY include/cpputils/ 
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}/cpputils
)

configure_package_config_file(
    "${CMAKE_CURRENT_SOURCE_DIR}/cpputilsConfig.cmake.in"
    "${CMAKE_CURRENT_BINARY_DIR}/cpputilsConfig.cmake"
    INSTALL_DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/cpputils
)

write_basic_package_version_file(
    "${CMAKE_CURRENT_BINARY_DIR}/cpputilsConfigVersion.cmake"
    VERSION ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion
)

install(EXPORT cpputilsTargets
    FILE cpputilsTargets.cmake
    NAMESPACE cpputils::
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/cpputils
)

install(FILES
    "${CMAKE_CURRENT_BINARY_DIR}/cpputilsConfig.cmake"
    "${CMAKE_CURRENT_BINARY_DIR}/cpputilsConfigVersion.cmake"
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/cpputils
)