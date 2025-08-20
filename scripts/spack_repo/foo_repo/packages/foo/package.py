from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage

class Foo(CMakePackage):
    homepage = "https://github.com/foo"
    git = "https://github.com/foo.git"

    version("develop", branch="develop")

    # Basics
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    
    # NOTE - this commented out line is what produces the message-less error
    # depends_on("mpi")

    depends_on("cmake@3.14:", type="build")
