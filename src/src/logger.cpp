#include "cpputils/logger.hpp"
#include <spdlog/spdlog.h>

namespace cpputils {
    void init_logger(const std::string& log_level) {
        spdlog::set_level(spdlog::level::from_str(log_level));
    }
    void log_info(const std::string& msg) {
        spdlog::info(msg);
    }
}