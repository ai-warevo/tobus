set(TOBUS_SOURCES
    errors.cpp
    transport_kind.cpp
    event_bus_factory.cpp
    detail/dispatcher.cpp
    detail/dispatcher.hpp
    transports/in_process_bus.cpp
    transports/framed_bus.cpp)

set(TOBUS_HEADERS
    ../include/aw/tobus/errors.hpp
    ../include/aw/tobus/event_bus.hpp
    ../include/aw/tobus/event_bus_config.hpp
    ../include/aw/tobus/event_bus_factory.hpp
    ../include/aw/tobus/event_handler.hpp
    ../include/aw/tobus/event_traits.hpp
    ../include/aw/tobus/detail/binary_event_traits_helpers.hpp
    ../include/aw/tobus/detail/event_traits_impl.hpp
    ../include/aw/tobus/event_traits/binary_event_traits.hpp
    ../include/aw/tobus/event_traits/json_event_traits.hpp
    ../include/aw/tobus/event_type_id.hpp
    ../include/aw/tobus/subscription.hpp
    ../include/aw/tobus/tobus.hpp
    ../include/aw/tobus/transport_kind.hpp
    ../include/aw/tobus/transports/framed_bus.hpp
    ../include/aw/tobus/transports/in_process_bus.hpp
    ../include/aw/tobus/transports/unix_socket_bus.hpp
    ../include/aw/tobus/transports/tcp_server_bus.hpp
    ../include/aw/tobus/transports/http_bus.hpp
    ../include/aw/tobus/transports/websocket_bus.hpp
    ../include/aw/tobus/transports/redis_bus.hpp
    ../include/aw/tobus/transports/zeromq_bus.hpp
    ../include/aw/tobus/transports/rabbitmq_bus.hpp
    ../include/aw/tobus/transports/kafka_bus.hpp)

if(TOBUS_ENABLE_UNIX_SOCKET)
    list(APPEND TOBUS_SOURCES transports/unix_socket_bus.cpp)
endif()
if(TOBUS_ENABLE_TCP_SERVER)
    list(APPEND TOBUS_SOURCES transports/tcp_server_bus.cpp)
endif()
if(TOBUS_ENABLE_HTTP)
    list(APPEND TOBUS_SOURCES transports/http_bus.cpp)
endif()
if(TOBUS_ENABLE_WEBSOCKET)
    list(APPEND TOBUS_SOURCES transports/websocket_bus.cpp)
endif()

aw_add_library(TARGET tobus TYPE STATIC ALIAS aw::tobus
    SOURCES ${TOBUS_SOURCES}
    HEADERS ${TOBUS_HEADERS}
    PUBLIC_INCLUDE_DIRS ${CMAKE_CURRENT_SOURCE_DIR}/../include
    PRIVATE_INCLUDE_DIRS ${CMAKE_CURRENT_SOURCE_DIR}
    PUBLIC_LINKS aw::tpl Threads::Threads)

if(TOBUS_WARNINGS_AS_ERRORS)
    aw_configure_compiler(TARGET tobus STRICT_WARNINGS)
endif()

if(AW_ENABLE_COVERAGE)
    target_compile_options(tobus PRIVATE --coverage)
    target_link_options(tobus PRIVATE --coverage)
endif()

set(_tobus_socket_transports UNIX_SOCKET TCP_SERVER HTTP WEBSOCKET)
set(_tobus_broker_transports REDIS ZEROMQ RABBITMQ KAFKA)
foreach(_transport IN LISTS _tobus_socket_transports _tobus_broker_transports)
    if(TOBUS_ENABLE_${_transport})
        target_compile_definitions(tobus PUBLIC TOBUS_HAS_${_transport}=1)
    else()
        target_compile_definitions(tobus PUBLIC TOBUS_HAS_${_transport}=0)
    endif()
endforeach()

if(TOBUS_ENABLE_JSON)
    target_compile_definitions(tobus PUBLIC TOBUS_HAS_JSON=1)
    target_link_libraries(tobus PUBLIC nlohmann_json::nlohmann_json)
endif()

if(TOBUS_INSTALL)
    aw_install_library(TARGET tobus NAME tobus NS aw::tobus DEPENDENCIES "tpl 3.1" Threads)
endif()
