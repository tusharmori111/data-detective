
import platform
import sys


def describe_environment() -> str:
    """Return a one-line description of Python version and OS."""	
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    operating_system = platform.platform()

    return f"Python {python_version} on {operating_system}"


if __name__ == "__main__":
    print(describe_environment())

