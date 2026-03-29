"""
WhatsApp Extension for OpenClaw (Python)

Provides WhatsApp messaging integration as a channel plugin.
"""

from typing import Any, Dict, List, Optional
from openclaw.plugin_sdk import (
    ChannelPlugin,
    ChannelMeta,
    ChannelType,
    OpenClawPluginApi,
    AccountConfig,
    empty_plugin_config_schema,
)


class WhatsAppAccountConfig(AccountConfig):
    """WhatsApp account configuration."""
    phone_number: Optional[str] = None
    api_key: Optional[str] = None
    business_account_id: Optional[str] = None


class WhatsAppChannelPlugin(ChannelPlugin[WhatsAppAccountConfig]):
    """WhatsApp channel plugin implementation."""
    
    id = "whatsapp"
    name = "WhatsApp"
    description = "WhatsApp channel plugin for OpenClaw"
    
    meta = ChannelMeta(
        id="whatsapp",
        name="WhatsApp",
        description="WhatsApp messaging integration",
        type=ChannelType.CHAT,
        icon_url="https://whatsapp.com/img/whatsapp-logo.png",
        color="#25D366",
    )
    
    config_schema = empty_plugin_config_schema()
    
    def __init__(self):
        self._api: Optional[OpenClawPluginApi] = None
        self._runtime: Optional[Any] = None
    
    def register(self, api: OpenClawPluginApi) -> None:
        """Register the WhatsApp plugin with OpenClaw runtime."""
        self._api = api
        self._runtime = api.runtime
        api.register_channel(self)
    
    async def send_message(
        self,
        target: str,
        content: str,
        **kwargs
    ) -> Any:
        """Send a message to a WhatsApp contact."""
        raise NotImplementedError("WhatsApp message sending not yet implemented in Python version")
    
    async def list_accounts(self) -> List[Dict[str, Any]]:
        return []
    
    async def get_account_info(self, account_id: str) -> Optional[Dict[str, Any]]:
        return None


whatsapp_plugin = WhatsAppChannelPlugin()


def create_plugin() -> WhatsAppChannelPlugin:
    """Factory function to create a new WhatsApp plugin instance."""
    return WhatsAppChannelPlugin()


__all__ = [
    "WhatsAppAccountConfig",
    "WhatsAppChannelPlugin",
    "whatsapp_plugin",
    "create_plugin",
]
