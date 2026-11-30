cmake_minimum_required(VERSION 3.23)

include(FetchContent)
FetchContent_Declare(
    aw_cmake_modules
    GIT_REPOSITORY https://github.com/ai-warevo/template_cpp
    GIT_TAG main
    GIT_SHALLOW ON)
FetchContent_MakeAvailable(aw_cmake_modules)
list(APPEND CMAKE_MODULE_PATH "${aw_cmake_modules_SOURCE_DIR}/cmake")

include(AWProject)
aw_project_prepare(NAME tobus NAMESPACE aw::tobus VERSION_FILE "${CMAKE_CURRENT_SOURCE_DIR}/VERSION")
project(${AW_PROJECT_NAME} VERSION ${AW_PROJECT_VERSION} LANGUAGES CXX)
aw_project_setup(PREFIX TOBUS BUILD_TESTS BUILD_EXAMPLES INSTALL)

find_package(Threads REQUIRED)
aw_check_cxx23_runtime()

include(DependencyCache)

option(TOBUS_ENABLE_UNIX_SOCKET "Build the UnixSocketBus stub" OFF)
option(TOBUS_ENABLE_TCP_SERVER "Build the TCPServerBus stub" OFF)
option(TOBUS_ENABLE_HTTP "Build the HTTPBus transport" OFF)
option(TOBUS_ENABLE_WEBSOCKET "Build the WebSocketBus stub" OFF)
option(TOBUS_ENABLE_REDIS "Enable the RedisBus stub (header-only)" OFF)
option(TOBUS_ENABLE_ZEROMQ "Enable the ZeroMQBus stub (header-only)" OFF)
option(TOBUS_ENABLE_RABBITMQ "Enable the RabbitMQBus stub (header-only)" OFF)
option(TOBUS_ENABLE_KAFKA "Enable the KafkaBus stub (header-only)" OFF)
option(TOBUS_ENABLE_JSON "Build with nlohmann/json support for JsonEventTraits" OFF)

# Clear empty FETCHCONTENT_SOURCE_DIR_<X> cache entries (CMake 4.3 compatibility)
foreach(_dep IN ITEMS AW_TPL CATCH2 NLOHMANN_JSON)
    if(DEFINED "FETCHCONTENT_SOURCE_DIR_${_dep}" AND
            "${FETCHCONTENT_SOURCE_DIR_${_dep}}" STREQUAL "")
        unset("FETCHCONTENT_SOURCE_DIR_${_dep}" CACHE)
    endif()
endforeach()

if(NOT TARGET aw::tpl)
    aw_fetch_dependency(
        NAME aw_tpl
        GIT_REPOSITORY https://github.com/ai-warevo/tpl.git
        GIT_TAG main
        OPTIONS
            AW_TPL_BUILD_TESTS OFF
            AW_TPL_BUILD_EXAMPLES OFF
            AW_TPL_INSTALL OFF)
    set(TOBUS_AW_TPL_FETCHED TRUE)
endif()

if(TOBUS_AW_TPL_FETCHED AND TOBUS_INSTALL)
    set(TOBUS_INSTALL OFF)
endif()

if(TOBUS_ENABLE_JSON AND NOT TARGET nlohmann_json::nlohmann_json)
    aw_fetch_dependency(
        NAME nlohmann_json
        GIT_REPOSITORY https://github.com/nlohmann/json.git
        GIT_TAG v3.11.3
        OPTIONS
            JSON_BuildTests OFF)
endif()

add_subdirectory(include)
add_subdirectory(src)

if(TOBUS_BUILD_EXAMPLES)
    add_subdirectory(examples)
endif()

foreach(_dep IN ITEMS CATCH2)
    if(DEFINED "FETCHCONTENT_SOURCE_DIR_${_dep}" AND
            "${FETCHCONTENT_SOURCE_DIR_${_dep}}" STREQUAL "")
        unset("FETCHCONTENT_SOURCE_DIR_${_dep}" CACHE)
    endif()
endforeach()

aw_setup_tests(OPTION TOBUS_BUILD_TESTS DIRECTORY tests)
