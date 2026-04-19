#include <cpputils/logger.hpp>
#include <iostream>

int main()
{
    cpputils::init_logger("info");
    cpputils::log_info("cpputils conda package linked successfully from Visual Studio + CMake!");

    std::cout << "Test completed successfully.\n";
    return 0;
}