"""
Logging utilities for OpenClaw.

Provides structured logging with console capture, redaction, and subsystem support.
"""

import logging
import sys
import os
from typing import Optional, Dict, Any, List
from datetime import datetime
from enum import IntEnum


class LogLevel(IntEnum):
    """Log level enumeration matching standard logging levels."""
    DEBUG = 10
    INFO = 20
    WARN = 30
    WARNING = 30
    ERROR = 40
    FATAL = 50
    CRITICAL = 50


# Map of log level names to values
LOG_LEVELS: Dict[str, int] = {
    "debug": LogLevel.DEBUG,
    "info": LogLevel.INFO,
    "warn": LogLevel.WARN,
    "warning": LogLevel.WARNING,
    "error": LogLevel.ERROR,
    "fatal": LogLevel.FATAL,
    "critical": LogLevel.CRITICAL,
}


def get_log_level_from_env() -> int:
    """Get log level from OPENCLAW_LOG_LEVEL environment variable."""
    level_str = os.environ.get("OPENCLAW_LOG_LEVEL", "info").lower()
    return LOG_LEVELS.get(level_str, LogLevel.INFO)


class SubsystemLogger:
    """Logger wrapper for a specific subsystem."""
    
    def __init__(self, name: str, parent: Optional[logging.Logger] = None):
        self.name = name
        self.logger = parent or logging.getLogger(name)
    
    def debug(self, msg: str, *args, **kwargs):
        self.logger.debug(msg, *args, **kwargs)
    
    def info(self, msg: str, *args, **kwargs):
        self.logger.info(msg, *args, **kwargs)
    
    def warn(self, msg: str, *args, **kwargs):
        self.logger.warning(msg, *args, **kwargs)
    
    def warning(self, msg: str, *args, **kwargs):
        self.logger.warning(msg, *args, **kwargs)
    
    def error(self, msg: str, *args, **kwargs):
        self.logger.error(msg, *args, **kwargs)
    
    def fatal(self, msg: str, *args, **kwargs):
        self.logger.critical(msg, *args, **kwargs)
    
    def critical(self, msg: str, *args, **kwargs):
        self.logger.critical(msg, *args, **kwargs)
    
    def child(self, name: str) -> "SubsystemLogger":
        """Create a child logger for a sub-subsystem."""
        return SubsystemLogger(f"{self.name}.{name}", self.logger)


def get_subsystem_logger(name: str) -> SubsystemLogger:
    """Get a logger for a specific subsystem."""
    return SubsystemLogger(name)


# Identifier redaction patterns
REDACTION_PATTERNS: List[str] = [
    # API keys (common patterns)
    r"sk-[a-zA-Z0-9]{20,}",
    r"api[_-]?key[\"']?\s*[:=]\s*[\"']?[a-zA-Z0-9]{16,}",
    # Tokens
    r"token[\"']?\s*[:=]\s*[\"']?[a-zA-Z0-9\-_.]{20,}",
    r"bearer\s+[a-zA-Z0-9\-_.]{20,}",
    # Passwords
    r"password[\"']?\s*[:=]\s*[\"']?[^\"'\s]+",
    # AWS credentials
    r"AKIA[0-9A-Z]{16}",
    r"aws[_-]?secret[_-]?access[_-]?key[\"']?\s*[:=]\s*[\"']?[a-zA-Z0-9/+=]{40}",
    # Private keys
    r"-----BEGIN (?:RSA |EC |DSA )?PRIVATE KEY-----",
    # Generic secrets
    r"secret[\"']?\s*[:=]\s*[\"']?[a-zA-Z0-9\-_]{16,}",
]


def redact_identifiers(text: str) -> str:
    """Redact sensitive identifiers from text."""
    import re
    
    result = text
    for pattern in REDACTION_PATTERNS:
        result = re.sub(pattern, "[REDACTED]", result, flags=re.IGNORECASE)
    
    # Redact common environment variable values
    sensitive_env_vars = ["PASSWORD", "SECRET", "TOKEN", "KEY", "CREDENTIAL"]
    for var_name in sensitive_env_vars:
        value = os.environ.get(var_name)
        if value and len(value) > 8:
            result = result.replace(value, "[REDACTED]")
    
    return result


class ConsoleCapture:
    """Capture console output and redirect to structured logs."""
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        self.logger = logger or logging.getLogger("console")
        self.original_stdout = None
        self.original_stderr = None
        self._enabled = False
    
    def enable(self):
        """Enable console capture."""
        if self._enabled:
            return
        
        self.original_stdout = sys.stdout
        self.original_stderr = sys.stderr
        
        # Note: Full console capture requires more complex implementation
        # This is a simplified version
        self._enabled = True
    
    def disable(self):
        """Disable console capture."""
        if not self._enabled:
            return
        
        if self.original_stdout:
            sys.stdout = self.original_stdout
        if self.original_stderr:
            sys.stderr = self.original_stderr
        
        self._enabled = False


_console_capture: Optional[ConsoleCapture] = None


def enable_console_capture():
    """Enable global console capture."""
    global _console_capture
    if _console_capture is None:
        _console_capture = ConsoleCapture()
    _console_capture.enable()


def disable_console_capture():
    """Disable global console capture."""
    global _console_capture
    if _console_capture:
        _console_capture.disable()


def setup_logging(
    level: Optional[int] = None,
    format_string: Optional[str] = None,
    log_file: Optional[str] = None,
) -> None:
    """
    Set up the logging system.
    
    Args:
        level: Log level (default from env)
        format_string: Log format string
        log_file: Optional file to write logs to
    """
    if level is None:
        level = get_log_level_from_env()
    
    if format_string is None:
        format_string = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    
    # Configure root logger
    logging.basicConfig(
        level=level,
        format=format_string,
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    
    # Add file handler if specified
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(logging.Formatter(format_string))
        logging.getLogger().addHandler(file_handler)


def format_timestamp(dt: Optional[datetime] = None) -> str:
    """Format a datetime as an ISO-like timestamp string."""
    if dt is None:
        dt = datetime.now()
    return dt.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]
