set(TOBUS_HEADERS
    aw/tobus/errors.hpp
    aw/tobus/event_bus.hpp
    aw/tobus/event_bus_config.hpp
    aw/tobus/event_bus_factory.hpp
    aw/tobus/event_handler.hpp
    aw/tobus/event_traits.hpp
    aw/tobus/detail/binary_event_traits_helpers.hpp
    aw/tobus/detail/event_traits_impl.hpp
    aw/tobus/event_traits/binary_event_traits.hpp
    aw/tobus/event_traits/json_event_traits.hpp
    aw/tobus/event_type_id.hpp
    aw/tobus/subscription.hpp
    aw/tobus/tobus.hpp
    aw/tobus/transport_kind.hpp
    aw/tobus/transports/framed_bus.hpp
    aw/tobus/transports/in_process_bus.hpp
    aw/tobus/transports/unix_socket_bus.hpp
    aw/tobus/transports/tcp_server_bus.hpp
    aw/tobus/transports/http_bus.hpp
    aw/tobus/transports/websocket_bus.hpp
    aw/tobus/transports/redis_bus.hpp
    aw/tobus/transports/zeromq_bus.hpp
    aw/tobus/transports/rabbitmq_bus.hpp
    aw/tobus/transports/kafka_bus.hpp)

foreach(_h IN LISTS TOBUS_HEADERS)
    list(APPEND TOBUS_HEADERS_ABS "${CMAKE_CURRENT_SOURCE_DIR}/${_h}")
endforeach()
set(TOBUS_HEADERS_ABS ${TOBUS_HEADERS_ABS} PARENT_SCOPE)
