#pragma once
#include <string>
#include <nlohmann/json.hpp>

namespace cpputils {
    std::string to_json_string(const nlohmann::json& j);
}