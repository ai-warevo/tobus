add_executable(tobus_tests
    test_event_types.cpp
    test_errors_coverage.cpp
    test_in_process_bus.cpp
    test_subscription.cpp
    test_factory.cpp
    test_stubs.cpp
    test_http_bus.cpp
    test_event_traits.cpp
    test_framed_bus_coverage.cpp
)

target_link_libraries(tobus_tests PRIVATE aw::tobus Catch2::Catch2WithMain)
target_include_directories(tobus_tests PRIVATE "${CMAKE_SOURCE_DIR}/src")

add_test(NAME tobus COMMAND tobus_tests)
add_test(NAME tobus_concurrency COMMAND tobus_tests "[threads]")
set_tests_properties(tobus_concurrency PROPERTIES LABELS "concurrency" TIMEOUT 120)
