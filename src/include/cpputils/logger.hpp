#pragma once
#include <string>

namespace cpputils {
    void init_logger(const std::string& log_level = "info");
    void log_info(const std::string& msg);
}