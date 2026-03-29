"""
OpenClaw Python Project

This directory contains the Python rewrite of OpenClaw, a multi-channel AI gateway.

## Structure

- `openclaw/` - Main package with core functionality
  - `shared/` - Shared utilities (string normalization, requirements evaluation)
  - `logging/` - Logging infrastructure
  - `infra/` - Infrastructure utilities (env, binaries, ports)
  - `plugin_sdk/` - Plugin SDK for extensions
  - `config/` - Configuration management
  - `cli/` - Command-line interface
  - `agents/` - Agent implementations
  - `channels/` - Channel implementations
  - `gateway/` - Gateway server
  - And more...

## Installation

```bash
pip install -e .
```

## Usage

```python
from openclaw import (
    normalize_string_entries,
    Requirements,
    evaluate_requirements,
    setup_logging,
    enable_console_capture,
)

# Set up logging
setup_logging()
enable_console_capture()

# Use utilities
entries = normalize_string_entries(["  hello  ", "  world  ", ""])
print(entries)  # ['hello', 'world']
```

## Extensions

Extensions are in the `/workspace/python_extensions/` directory:
- `slack/` - Slack integration
- `telegram/` - Telegram integration  
- `whatsapp/` - WhatsApp integration
- And more...

## Development

This is a work-in-progress rewrite of the TypeScript/JavaScript OpenClaw project.
The goal is to provide equivalent functionality in Python.
"""

__version__ = "2026.2.23"
