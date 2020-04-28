from conans import ConanFile, CMake


# this is taken from
# https://github.com/conan-io/conan-center-index/tree/master/recipes/ms-gsl

class GslMicrosoftConan(ConanFile):
    name = "ms-gsl"
    description = "Microsoft implementation of the Guidelines Support Library"
    url = "https://github.com/conan-io/conan-center-index"
    homepage = "https://github.com/microsoft/GSL"
    topics = ("gsl", "header-only")
    license = "MIT"
    no_copy_source = True
    version = "3.0.0"
    _source_subfolder = "source_subfolder"

    #  There are three configuration options for this GSL implementation's behavior
    #  when pre/post conditions on the GSL types are violated:
    #
    #  1. GSL_TERMINATE_ON_CONTRACT_VIOLATION: std::terminate will be called (default)
    #  2. GSL_THROW_ON_CONTRACT_VIOLATION: a gsl::fail_fast exception will be thrown
    #  3. GSL_UNENFORCED_ON_CONTRACT_VIOLATION: nothing happens
    #
    # Warning: This behavior **may** change in the future according to
    # https://github.com/microsoft/GSL/releases/tag/v2.1.0 which states that
    # "Contract violation will always result in termination."
    options = {"on_contract_violation": ["terminate", "throw", "unenforced"]}

    default_options = {"on_contract_violation": "terminate"}

    _contract_map = {
        "terminate": "GSL_TERMINATE_ON_CONTRACT_VIOLATION",
        "throw": "GSL_THROW_ON_CONTRACT_VIOLATION",
        "unenforced": "GSL_UNENFORCED_ON_CONTRACT_VIOLATION",
    }

    def source(self):
        self.run("git clone https://github.com/microsoft/GSL.git")
        self.run("cd GSL && git checkout v{}".format(self.version))

    def _configure_cmake(self):
        cmake = CMake(self)
        cmake.configure(source_folder="GSL")
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build()

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()
