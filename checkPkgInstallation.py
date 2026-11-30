import importlib.util
import sys

package_name = "openai"  # Replace with your library name

# 1. Check if the library is accessible in the current environment
is_installed = importlib.util.find_spec(package_name) is not None

# 2. Check if Python is currently running inside a virtual environment
in_venv = sys.prefix != sys.base_prefix

print(f"In virtual environment: {in_venv}")
print(f"'{package_name}' available here: {is_installed}")
