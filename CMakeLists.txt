cmake_minimum_required(VERSION 3.23)

file(READ "${CMAKE_CURRENT_SOURCE_DIR}/VERSION" PROJECT_VERSION)
string(STRIP "${PROJECT_VERSION}" PROJECT_VERSION)

project(aw-tobus VERSION ${PROJECT_VERSION} LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Options
option(AW_TOBUS_BUILD_TESTS    "Build tobus tests"    ON)
option(AW_TOBUS_BUILD_EXAMPLES "Build tobus examples" OFF)
option(AW_TOBUS_INSTALL        "Install tobus"        ON)

option(AW_TOBUS_ENABLE_UNIX_SOCKET "Build the UnixSocketBus stub"              OFF)
option(AW_TOBUS_ENABLE_TCP_SERVER  "Build the TCPServerBus stub"               OFF)
option(AW_TOBUS_ENABLE_HTTP        "Build the HTTPBus transport"               OFF)
option(AW_TOBUS_ENABLE_WEBSOCKET   "Build the WebSocketBus stub"               OFF)
option(AW_TOBUS_ENABLE_REDIS       "Enable the RedisBus stub (header-only)"    OFF)
option(AW_TOBUS_ENABLE_ZEROMQ      "Enable the ZeroMQBus stub (header-only)"   OFF)
option(AW_TOBUS_ENABLE_RABBITMQ    "Enable the RabbitMQBus stub (header-only)" OFF)
option(AW_TOBUS_ENABLE_KAFKA       "Enable the KafkaBus stub (header-only)"    OFF)
option(AW_TOBUS_ENABLE_JSON        "Build with nlohmann/json support"          OFF)

find_package(Threads REQUIRED)
find_package(aw_tpl REQUIRED)

if(TOBUS_ENABLE_JSON)
    find_package(nlohmann_json REQUIRED)
endif()

# Sources
set(AW_TOBUS_SOURCES
    src/errors.cpp
    src/transport_kind.cpp
    src/event_bus_factory.cpp
    src/detail/dispatcher.cpp
    src/transports/in_process_bus.cpp
    src/transports/framed_bus.cpp
)

if(AW_TOBUS_ENABLE_UNIX_SOCKET)
    list(APPEND AW_TOBUS_SOURCES src/transports/unix_socket_bus.cpp)
endif()
if(AW_TOBUS_ENABLE_TCP_SERVER)
    list(APPEND AW_TOBUS_SOURCES src/transports/tcp_server_bus.cpp)
endif()
if(AW_TOBUS_ENABLE_HTTP)
    list(APPEND AW_TOBUS_SOURCES src/transports/http_bus.cpp)
endif()
if(AW_TOBUS_ENABLE_WEBSOCKET)
    list(APPEND AW_TOBUS_SOURCES src/transports/websocket_bus.cpp)
endif()

# Library: aw::tobus
add_library(aw_tobus STATIC ${AW_TOBUS_SOURCES})
add_library(aw::tobus ALIAS aw_tobus)

target_include_directories(aw_tobus
    PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
        $<INSTALL_INTERFACE:include>
    PRIVATE
        ${CMAKE_CURRENT_SOURCE_DIR}/src
)

target_link_libraries(aw_tobus PUBLIC aw::aw_tpl Threads::Threads)

foreach(_transport IN ITEMS UNIX_SOCKET TCP_SERVER HTTP WEBSOCKET REDIS ZEROMQ RABBITMQ KAFKA)
    if(AW_TOBUS_ENABLE_${_transport})
        target_compile_definitions(aw_tobus PUBLIC AW_TOBUS_HAS_${_transport}=1)
    else()
        target_compile_definitions(aw_tobus PUBLIC AW_TOBUS_HAS_${_transport}=0)
    endif()
endforeach()

if(AW_TOBUS_ENABLE_JSON)
    target_compile_definitions(aw_tobus PUBLIC AW_TOBUS_HAS_JSON=1)
    target_link_libraries(aw_tobus PUBLIC nlohmann_json::nlohmann_json)
else()
    target_compile_definitions(aw_tobus PUBLIC AW_TOBUS_HAS_JSON=0)
endif()

# Tests
include(CTest)
if(AW_TOBUS_BUILD_TESTS AND BUILD_TESTING)
    if(NOT Catch2_FOUND)
        find_package(Catch2 QUIET)
    endif()
    
    if(Catch2_FOUND)
        add_subdirectory(tests)
    else()
        message(STATUS "Catch2 not found; skipping tobus tests")
    endif()
endif()

# Install
if(AW_TOBUS_INSTALL)
    include(GNUInstallDirs)
    include(CMakePackageConfigHelpers)
    
    install(TARGETS aw_tobus EXPORT aw_tobus-targets
        LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
        ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    )
    
    install(DIRECTORY include/aw DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
    
    install(EXPORT aw_tobus-targets
        FILE aw_tobusTargets.cmake
        NAMESPACE aw::
        DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/aw_tobus
    )
    
    configure_package_config_file(
        ${CMAKE_CURRENT_SOURCE_DIR}/aw_tobusConfig.cmake.in
        ${CMAKE_CURRENT_BINARY_DIR}/aw_tobusConfig.cmake
        INSTALL_DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/aw_tobus
    )
    
    write_basic_package_version_file(
        ${CMAKE_CURRENT_BINARY_DIR}/aw_tobusConfigVersion.cmake
        VERSION ${PROJECT_VERSION}
        COMPATIBILITY SameMinorVersion
    )
    
    install(FILES
        ${CMAKE_CURRENT_BINARY_DIR}/aw_tobusConfig.cmake
        ${CMAKE_CURRENT_BINARY_DIR}/aw_tobusConfigVersion.cmake
        DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/aw_tobus
    )
endif()
