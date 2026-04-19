#include "cpputils/json_utils.hpp"

namespace cpputils {
    std::string to_json_string(const nlohmann::json& j) {
        return j.dump(4);
    }
}
