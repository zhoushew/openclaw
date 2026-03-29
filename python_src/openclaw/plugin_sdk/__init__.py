"""
OpenClaw Plugin SDK for Python.

Provides the base classes and interfaces for creating OpenClaw extensions.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Callable, TypeVar, Generic
from enum import Enum


class ChannelType(str, Enum):
    """Types of communication channels."""
    CHAT = "chat"
    VOICE = "voice"
    VIDEO = "video"
    EMAIL = "email"
    SMS = "sms"


@dataclass
class ChannelMeta:
    """Metadata describing a communication channel."""
    id: str
    name: str
    description: str
    type: ChannelType = ChannelType.CHAT
    icon_url: Optional[str] = None
    color: Optional[str] = None


@dataclass
class PluginConfig:
    """Base plugin configuration."""
    enabled: bool = True
    debug: bool = False


@dataclass
class AccountConfig:
    """Base account configuration."""
    id: str
    name: Optional[str] = None
    enabled: bool = True


T = TypeVar('T', bound=AccountConfig)


@dataclass
class Message:
    """Represents a message in a channel."""
    id: str
    content: str
    sender_id: str
    timestamp: float
    thread_id: Optional[str] = None
    attachments: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SendMessageResult:
    """Result of sending a message."""
    success: bool
    message_id: Optional[str] = None
    error: Optional[str] = None


@dataclass
class PairingContext:
    """Context for device/account pairing."""
    id: str
    status: str
    hint: Optional[str] = None


class RuntimeAPI(ABC):
    """Runtime API provided to plugins."""
    
    @property
    @abstractmethod
    def config(self) -> "ConfigAPI":
        """Get the configuration API."""
        pass
    
    @property
    @abstractmethod
    def channel(self) -> "ChannelAPI":
        """Get the channel API."""
        pass
    
    @property
    @abstractmethod
    def logger(self) -> Any:
        """Get the logger for this plugin."""
        pass


class ConfigAPI(ABC):
    """Configuration management API."""
    
    @abstractmethod
    def load_config(self) -> Dict[str, Any]:
        """Load the current configuration."""
        pass
    
    @abstractmethod
    def save_config(self, config: Dict[str, Any]) -> None:
        """Save configuration changes."""
        pass
    
    @abstractmethod
    def get_section(self, section: str) -> Dict[str, Any]:
        """Get a specific configuration section."""
        pass
    
    @abstractmethod
    def set_section(self, section: str, data: Dict[str, Any]) -> None:
        """Set a configuration section."""
        pass


class ChannelAPI(ABC):
    """Channel operations API."""
    
    @abstractmethod
    async def send_message(self, target: str, content: str, **kwargs) -> SendMessageResult:
        """Send a message to a target."""
        pass
    
    @abstractmethod
    async def list_accounts(self) -> List[Dict[str, Any]]:
        """List available accounts."""
        pass
    
    @abstractmethod
    async def get_account_info(self, account_id: str) -> Optional[Dict[str, Any]]:
        """Get information about an account."""
        pass


class OpenClawPluginApi:
    """API provided to plugins during registration."""
    
    def __init__(self, runtime: RuntimeAPI):
        self._runtime = runtime
        self._channels: List["ChannelPlugin"] = []
        self._tools: List[Dict[str, Any]] = []
    
    @property
    def runtime(self) -> RuntimeAPI:
        """Get the runtime API."""
        return self._runtime
    
    def register_channel(self, plugin: "ChannelPlugin") -> None:
        """Register a channel plugin."""
        self._channels.append(plugin)
    
    def register_tool(self, tool: Dict[str, Any]) -> None:
        """Register a tool."""
        self._tools.append(tool)
    
    @property
    def channels(self) -> List["ChannelPlugin"]:
        """Get registered channels."""
        return self._channels
    
    @property
    def tools(self) -> List[Dict[str, Any]]:
        """Get registered tools."""
        return self._tools


def empty_plugin_config_schema() -> Dict[str, Any]:
    """Return an empty plugin configuration schema."""
    return {
        "type": "object",
        "properties": {},
        "additionalProperties": False,
    }


class ChannelPlugin(ABC, Generic[T]):
    """Base class for channel plugins."""
    
    id: str
    name: str
    description: str
    meta: ChannelMeta
    config_schema: Dict[str, Any] = field(default_factory=empty_plugin_config_schema)
    onboarding: Optional[Any] = None
    pairing: Optional[Any] = None
    
    @abstractmethod
    def register(self, api: OpenClawPluginApi) -> None:
        """Register the plugin with the OpenClaw runtime."""
        pass


class PluginBase(ABC):
    """Base class for all OpenClaw plugins."""
    
    id: str
    name: str
    description: str
    version: str = "1.0.0"
    config_schema: Dict[str, Any] = field(default_factory=empty_plugin_config_schema)
    
    @abstractmethod
    def register(self, api: OpenClawPluginApi) -> None:
        """Register the plugin with the OpenClaw runtime."""
        pass


__all__ = [
    # Enums
    "ChannelType",
    # Data classes
    "ChannelMeta",
    "PluginConfig",
    "AccountConfig",
    "Message",
    "SendMessageResult",
    "PairingContext",
    # APIs
    "RuntimeAPI",
    "ConfigAPI",
    "ChannelAPI",
    "OpenClawPluginApi",
    # Base classes
    "ChannelPlugin",
    "PluginBase",
    # Utilities
    "empty_plugin_config_schema",
]
