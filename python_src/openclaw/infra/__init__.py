"""
Infrastructure utilities for OpenClaw.

Provides environment handling, binary management, port utilities, and runtime checks.
"""

import os
import sys
import shutil
import socket
import platform
from typing import Optional, Dict, List, Any, Callable
from pathlib import Path


def normalize_env() -> None:
    """Normalize environment variables for consistent behavior."""
    # Ensure UTF-8 encoding
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    
    # Set default timezone
    os.environ.setdefault("TZ", "UTC")
    
    # Ensure PATH includes common locations
    common_paths = ["/usr/local/bin", "/opt/homebrew/bin", "~/.local/bin"]
    current_path = os.environ.get("PATH", "").split(os.pathsep)
    
    for path in common_paths:
        expanded = os.path.expanduser(path)
        if expanded not in current_path:
            current_path.insert(0, expanded)
    
    os.environ["PATH"] = os.pathsep.join(current_path)


def load_dotenv(quiet: bool = False) -> bool:
    """
    Load environment variables from .env file.
    
    Args:
        quiet: If True, suppress error messages
    
    Returns:
        True if .env was loaded successfully
    """
    try:
        from dotenv import load_dotenv as _load_dotenv
        return _load_dotenv(quiet=quiet)
    except ImportError:
        if not quiet:
            print("[openclaw] python-dotenv not installed, skipping .env loading")
        return False


# Binary cache
_binary_cache: Dict[str, bool] = {}


def ensure_binary(name: str, required: bool = True) -> Optional[str]:
    """
    Ensure a binary is available on PATH.
    
    Args:
        name: Name of the binary to check
        required: If True, raise error if not found
    
    Returns:
        Path to binary if found, None otherwise
    
    Raises:
        RuntimeError: If binary is required but not found
    """
    global _binary_cache
    
    if name in _binary_cache:
        if _binary_cache[name]:
            return shutil.which(name)
        elif required:
            raise RuntimeError(f"Required binary '{name}' not found")
        else:
            return None
    
    path = shutil.which(name)
    
    if path:
        _binary_cache[name] = True
        return path
    else:
        _binary_cache[name] = False
        if required:
            raise RuntimeError(f"Required binary '{name}' not found")
        return None


def ensure_openclaw_cli_on_path() -> None:
    """Ensure the openclaw CLI is accessible on PATH."""
    # The Python package should be importable
    try:
        import openclaw
    except ImportError:
        print("[openclaw] Warning: openclaw package not properly installed")


class PortInUseError(Exception):
    """Exception raised when a port is already in use."""
    
    def __init__(self, port: int, owner_info: Optional[str] = None):
        self.port = port
        self.owner_info = owner_info
        super().__init__(f"Port {port} is in use{': ' + owner_info if owner_info else ''}")


def describe_port_owner(port: int) -> Optional[str]:
    """
    Try to identify what process is using a port.
    
    Args:
        port: Port number to check
    
    Returns:
        Description of port owner if identifiable, None otherwise
    """
    # This is a simplified implementation
    # A full implementation would use psutil or platform-specific tools
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            return "Unknown process"
    except Exception:
        pass
    
    return None


def ensure_port_available(
    port: int,
    host: str = "127.0.0.1",
    timeout: float = 1.0,
) -> bool:
    """
    Check if a port is available for binding.
    
    Args:
        port: Port number to check
        host: Host address to check
        timeout: Connection timeout in seconds
    
    Returns:
        True if port is available
    
    Raises:
        PortInUseError: If port is already in use
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        result = sock.connect_ex((host, port))
        sock.close()
        
        if result == 0:
            owner = describe_port_owner(port)
            raise PortInUseError(port, owner)
        
        return True
    except PortInUseError:
        raise
    except Exception as e:
        # Socket errors generally mean port is available
        return True


def handle_port_error(error: PortInUseError, suggest_alternative: bool = True) -> int:
    """
    Handle a port-in-use error and optionally suggest an alternative.
    
    Args:
        error: The PortInUseError that occurred
        suggest_alternative: If True, find and return an alternative port
    
    Returns:
        Alternative port number if suggested, original port otherwise
    """
    print(f"[openclaw] Error: {error}")
    
    if suggest_alternative:
        # Find next available port
        for offset in range(1, 100):
            try:
                ensure_port_available(error.port + offset)
                print(f"[openclaw] Suggested alternative port: {error.port + offset}")
                return error.port + offset
            except PortInUseError:
                continue
    
    return error.port


def assert_supported_runtime() -> None:
    """Assert that the current runtime meets minimum requirements."""
    # Check Python version (3.9+)
    if sys.version_info < (3, 9):
        raise RuntimeError(
            f"Python 3.9+ required, got {sys.version_info.major}.{sys.version_info.minor}"
        )
    
    # Check platform support
    supported_platforms = ["linux", "darwin", "win32"]
    current_platform = sys.platform
    if current_platform not in supported_platforms:
        print(f"[openclaw] Warning: Unsupported platform '{current_platform}'")


def is_main_module(current_file: str) -> bool:
    """
    Check if the current module is being run as the main script.
    
    Args:
        current_file: The __file__ attribute of the calling module
    
    Returns:
        True if this module is the main entry point
    """
    return __name__ == "__main__"


def format_uncaught_error(error: BaseException) -> str:
    """Format an uncaught exception for logging."""
    import traceback
    
    lines = [
        f"{type(error).__name__}: {str(error)}",
        "",
        "Traceback:",
    ]
    lines.extend(traceback.format_tb(error.__traceback__))
    
    return "\n".join(lines)


def install_unhandled_rejection_handler() -> None:
    """Install handler for unhandled exceptions."""
    import threading
    
    def handle_exception(exc_type, exc_value, exc_traceback):
        if issubclass(exc_type, KeyboardInterrupt):
            return
        
        print(f"[openclaw] Unhandled exception:", file=sys.stderr)
        print(format_uncaught_error(exc_value), file=sys.stderr)
    
    threading.excepthook = handle_exception
    sys.excepthook = handle_exception


def get_platform() -> str:
    """Get normalized platform identifier."""
    system = platform.system().lower()
    machine = platform.machine().lower()
    
    # Normalize platform names
    if system == "darwin":
        system = "macos"
    elif system == "windows":
        system = "win32"
    
    return f"{system}-{machine}"


def get_temp_dir() -> Path:
    """Get the system temp directory."""
    return Path(tempfile.gettempdir())


def ensure_directory(path: Path) -> None:
    """Ensure a directory exists, creating it if necessary."""
    path.mkdir(parents=True, exist_ok=True)


import tempfile
