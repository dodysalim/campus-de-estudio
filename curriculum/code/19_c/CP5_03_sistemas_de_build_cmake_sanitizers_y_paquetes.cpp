// C++ · CP5 · Sistemas de build: CMake, sanitizers y paquetes
//
// EXPLICADO FÁCIL:
// Un proyecto grande necesita una receta automática para compilarse igual en cualquier
// computador. CMake es esa receta.
//
// FÓRMULAS / SINTAXIS:
//   CMakeLists.txt
//   target_link_libraries
//   Ninja
//   vcpkg
//   Conan
//   clang-tidy
//   -fsanitize
//   ccache

cmake_minimum_required(VERSION 3.20)
project(app CXX)
set(CMAKE_CXX_STANDARD 20)
add_library(nucleo src/nucleo.cpp)
target_include_directories(nucleo PUBLIC include)
add_executable(app src/main.cpp)
target_link_libraries(app PRIVATE nucleo)
target_compile_options(app PRIVATE -Wall -Wextra -fsanitize=address,undefined)
