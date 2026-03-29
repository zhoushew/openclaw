# OpenClaw Extensions (Python)

This directory contains Python rewrites of OpenClaw extensions/plugins.

## Available Extensions

| Extension | Description | Status |
|-----------|-------------|--------|
| slack | Slack messaging integration | ✅ Started |
| telegram | Telegram messaging integration | ✅ Started |
| whatsapp | WhatsApp messaging integration | ✅ Started |
| discord | Discord messaging integration | 📁 Directory created |
| matrix | Matrix protocol integration | 📁 Directory created |
| mattermost | Mattermost integration | 📁 Directory created |
| signal | Signal messaging integration | 📁 Directory created |
| And 25+ more... | See directory listing | 📁 Directories created |

## Installation

```bash
# Install all extensions
pip install -e .[all]

# Install specific extension
pip install -e .[slack]
pip install -e .[telegram]
pip install -e .[whatsapp]
```

## Creating a New Extension

1. Create a new directory under `python_extensions/`
2. Add an `__init__.py` with your plugin implementation
3. Follow the pattern in existing extensions

Example:
```python
from openclaw.plugin_sdk import ChannelPlugin, ChannelMeta, ChannelType

class MyChannelPlugin(ChannelPlugin):
    id = "mychannel"
    name = "My Channel"
    description = "My channel integration"
    
    meta = ChannelMeta(
        id="mychannel",
        name="My Channel",
        description="My channel integration",
        type=ChannelType.CHAT,
    )
    
    def register(self, api):
        api.register_channel(self)
```

## Development Status

This is a work-in-progress rewrite. Core infrastructure and some extensions
have been implemented, but many features still need to be ported from the
original TypeScript implementation.
