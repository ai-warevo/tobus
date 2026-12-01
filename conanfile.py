from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout, CMakeToolchain, CMakeDeps
from conan.tools.files import copy, load
import os


class AwTobusConan(ConanFile):
    name = "aw-tobus"
    description = "Typed event bus with pluggable transports"
    license = "MIT"
    settings = "os", "compiler", "build_type", "arch"
    options = {
        "shared": [True, False],
        "fPIC": [True, False],
        "enable_unix_socket": [True, False],
        "enable_tcp_server": [True, False],
        "enable_http": [True, False],
        "enable_websocket": [True, False],
        "enable_json": [True, False],
    }
    default_options = {
        "shared": False,
        "fPIC": True,
        "enable_unix_socket": False,
        "enable_tcp_server": False,
        "enable_http": False,
        "enable_websocket": False,
        "enable_json": False,
    }
    exports_sources = "CMakeLists.txt", "VERSION", "include/*", "src/*", "tests/*"
    exports = "tpl_version.txt"

    def export(self):
        tpl_version = load(self, os.path.join(os.path.dirname(self.recipe_folder), "tpl", "VERSION")).strip()
        with open(os.path.join(self.export_folder, "tpl_version.txt"), "w") as f:
            f.write(tpl_version)

    def set_version(self):
        self.version = load(self, os.path.join(self.recipe_folder, "VERSION")).strip()

    def requirements(self):
        tpl_version = load(self, os.path.join(self.recipe_folder, "tpl_version.txt")).strip()
        self.requires(f"aw-tpl/{tpl_version}")

    def config_options(self):
        if self.settings.os == "Windows":
            del self.options.fPIC

    def layout(self):
        cmake_layout(self)

    def generate(self):
        tc = CMakeToolchain(self)
        tc.variables["TOBUS_BUILD_TESTS"] = False
        tc.variables["TOBUS_BUILD_EXAMPLES"] = False
        tc.variables["TOBUS_INSTALL"] = False
        tc.variables["TOBUS_ENABLE_UNIX_SOCKET"] = self.options.enable_unix_socket
        tc.variables["TOBUS_ENABLE_TCP_SERVER"] = self.options.enable_tcp_server
        tc.variables["TOBUS_ENABLE_HTTP"] = self.options.enable_http
        tc.variables["TOBUS_ENABLE_WEBSOCKET"] = self.options.enable_websocket
        tc.variables["TOBUS_ENABLE_JSON"] = self.options.enable_json
        tc.generate()
        CMakeDeps(self).generate()

    def build(self):
        CMake(self).configure()
        CMake(self).build()

    def package(self):
        copy(self, "*.hpp",
             src=os.path.join(self.source_folder, "include"),
             dst=os.path.join(self.package_folder, "include"),
             keep_path=True)
        copy(self, "*.a",
             src=self.build_folder,
             dst=os.path.join(self.package_folder, "lib"),
             keep_path=False)

    def package_info(self):
        self.cpp_info.includedirs = ["include"]
        self.cpp_info.libs = ["tobus"]
        self.cpp_info.set_property("cmake_target_name", "aw::tobus")
        self.cpp_info.set_property("cmake_file_name", "aw-tobus")
