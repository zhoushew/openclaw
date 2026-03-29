"""
String normalization utilities for OpenClaw.

Provides functions for normalizing string entries, slugs, and hashes.
"""

from typing import Optional, List, Union


def normalize_string_entries(list_: Optional[List[Union[str, int]]] = None) -> List[str]:
    """Normalize a list of string/number entries by trimming and filtering empty values."""
    if list_ is None:
        list_ = []
    return [str(entry).strip() for entry in list_ if str(entry).strip()]


def normalize_string_entries_lower(list_: Optional[List[Union[str, int]]] = None) -> List[str]:
    """Normalize string entries and convert to lowercase."""
    return [entry.lower() for entry in normalize_string_entries(list_)]


def normalize_hyphen_slug(raw: Optional[str] = None) -> str:
    """
    Normalize a string into a hyphen-separated slug.
    
    - Trims whitespace and converts to lowercase
    - Replaces spaces with hyphens
    - Removes special characters (keeping alphanumeric, #, @, ., _, +, -)
    - Collapses multiple hyphens into one
    - Removes leading/trailing hyphens and dots
    """
    trimmed = raw.strip().lower() if raw else ""
    if not trimmed:
        return ""
    
    dashed = trimmed.replace(r"\s+", "-")
    import re
    cleaned = re.sub(r"[^a-z0-9#@._+-]+", "-", dashed)
    cleaned = re.sub(r"-{2,}", "-", cleaned)
    cleaned = re.sub(r"^[-.]+|[-.]+$", "", cleaned)
    
    return cleaned


def normalize_at_hash_slug(raw: Optional[str] = None) -> str:
    """
    Normalize a string into an @/# hash slug.
    
    - Trims whitespace and converts to lowercase
    - Removes leading @ or # prefixes
    - Replaces spaces and underscores with hyphens
    - Removes special characters (keeping alphanumeric and hyphens)
    - Collapses multiple hyphens into one
    - Removes leading/trailing hyphens
    """
    trimmed = raw.strip().lower() if raw else ""
    if not trimmed:
        return ""
    
    import re
    without_prefix = re.sub(r"^[@#]+", "", trimmed)
    dashed = re.sub(r"[\s_]+", "-", without_prefix)
    cleaned = re.sub(r"[^a-z0-9-]+", "-", dashed)
    cleaned = re.sub(r"-{2,}", "-", cleaned)
    cleaned = re.sub(r"^-+|-+$", "", cleaned)
    
    return cleaned
