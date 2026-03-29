"""
Requirements evaluation for OpenClaw extensions and agents.

Provides functionality to check if system requirements are satisfied,
including binary availability, environment variables, config files, and OS compatibility.
"""

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Any


@dataclass
class Requirements:
    """System requirements specification."""
    bins: List[str] = field(default_factory=list)
    any_bins: List[str] = field(default_factory=list)
    env: List[str] = field(default_factory=list)
    config: List[str] = field(default_factory=list)
    os: List[str] = field(default_factory=list)


@dataclass
class RequirementConfigCheck:
    """Result of a config requirement check."""
    path: str
    satisfied: bool


@dataclass
class RequirementsMetadata:
    """Metadata describing requirements."""
    requires: Optional[Dict[str, List[str]]] = None
    os: Optional[List[str]] = None


@dataclass
class RequirementRemote:
    """Remote capability checker."""
    has_bin: Optional[Callable[[str], bool]] = None
    has_any_bin: Optional[Callable[[List[str]], bool]] = None
    platforms: Optional[List[str]] = None


def resolve_missing_bins(
    required: List[str],
    has_local_bin: Callable[[str], bool],
    has_remote_bin: Optional[Callable[[str], bool]] = None
) -> List[str]:
    """Find which required binaries are missing locally and remotely."""
    missing = []
    for bin_name in required:
        if has_local_bin(bin_name):
            continue
        if has_remote_bin and has_remote_bin(bin_name):
            continue
        missing.append(bin_name)
    return missing


def resolve_missing_any_bins(
    required: List[str],
    has_local_bin: Callable[[str], bool],
    has_remote_any_bin: Optional[Callable[[List[str]], bool]] = None
) -> List[str]:
    """Check if any of the required binaries are available."""
    if not required:
        return []
    
    if any(has_local_bin(bin_name) for bin_name in required):
        return []
    
    if has_remote_any_bin and has_remote_any_bin(required):
        return []
    
    return required


def resolve_missing_os(
    required: List[str],
    local_platform: str,
    remote_platforms: Optional[List[str]] = None
) -> List[str]:
    """Check if the current OS platform is supported."""
    if not required:
        return []
    
    if local_platform in required:
        return []
    
    if remote_platforms and any(p in required for p in remote_platforms):
        return []
    
    return required


def resolve_missing_env(
    required: List[str],
    is_satisfied: Callable[[str], bool]
) -> List[str]:
    """Find which required environment variables are not set."""
    missing = []
    for env_name in required:
        if not is_satisfied(env_name):
            missing.append(env_name)
    return missing


def build_config_checks(
    required: List[str],
    is_satisfied: Callable[[str], bool]
) -> List[RequirementConfigCheck]:
    """Build a list of config file requirement checks."""
    return [
        RequirementConfigCheck(path=path_str, satisfied=is_satisfied(path_str))
        for path_str in required
    ]


@dataclass
class RequirementsEvaluationResult:
    """Result of requirements evaluation."""
    missing: Requirements
    eligible: bool
    config_checks: List[RequirementConfigCheck] = field(default_factory=list)


@dataclass
class RequirementsEvaluationWithRequired(RequirementsEvaluationResult):
    """Extended result including the full requirements spec."""
    required: Requirements = field(default_factory=Requirements)


def evaluate_requirements(
    always: bool,
    has_local_bin: Callable[[str], bool],
    local_platform: str,
    is_env_satisfied: Callable[[str], bool],
    is_config_satisfied: Callable[[str], bool],
    required: Requirements,
    has_remote_bin: Optional[Callable[[str], bool]] = None,
    has_remote_any_bin: Optional[Callable[[List[str]], bool]] = None,
    remote_platforms: Optional[List[str]] = None,
) -> RequirementsEvaluationResult:
    """
    Evaluate whether all requirements are satisfied.
    
    Args:
        always: If True, consider everything satisfied (for forced execution)
        has_local_bin: Function to check if a binary exists locally
        local_platform: Current OS platform identifier
        is_env_satisfied: Function to check if an env var is set
        is_config_satisfied: Function to check if a config file exists
        required: The requirements specification
        has_remote_bin: Optional function to check remote binary availability
        has_remote_any_bin: Optional function to check if any remote binary is available
        remote_platforms: Optional list of remote platform identifiers
    
    Returns:
        Evaluation result with missing requirements and eligibility status
    """
    missing_bins = resolve_missing_bins(
        required=required.bins,
        has_local_bin=has_local_bin,
        has_remote_bin=has_remote_bin,
    )
    
    missing_any_bins = resolve_missing_any_bins(
        required=required.any_bins,
        has_local_bin=has_local_bin,
        has_remote_any_bin=has_remote_any_bin,
    )
    
    missing_os = resolve_missing_os(
        required=required.os,
        local_platform=local_platform,
        remote_platforms=remote_platforms,
    )
    
    missing_env = resolve_missing_env(
        required=required.env,
        is_satisfied=is_env_satisfied,
    )
    
    config_checks = build_config_checks(
        required=required.config,
        is_satisfied=is_config_satisfied,
    )
    missing_config = [check.path for check in config_checks if not check.satisfied]
    
    if always:
        missing = Requirements(bins=[], any_bins=[], env=[], config=[], os=[])
    else:
        missing = Requirements(
            bins=missing_bins,
            any_bins=missing_any_bins,
            env=missing_env,
            config=missing_config,
            os=missing_os,
        )
    
    eligible = always or (
        len(missing.bins) == 0 and
        len(missing.any_bins) == 0 and
        len(missing.env) == 0 and
        len(missing.config) == 0 and
        len(missing.os) == 0
    )
    
    return RequirementsEvaluationResult(
        missing=missing,
        eligible=eligible,
        config_checks=config_checks,
    )


def evaluate_requirements_from_metadata(
    always: bool,
    has_local_bin: Callable[[str], bool],
    local_platform: str,
    is_env_satisfied: Callable[[str], bool],
    is_config_satisfied: Callable[[str], bool],
    metadata: Optional[RequirementsMetadata] = None,
    has_remote_bin: Optional[Callable[[str], bool]] = None,
    has_remote_any_bin: Optional[Callable[[List[str]], bool]] = None,
    remote_platforms: Optional[List[str]] = None,
) -> RequirementsEvaluationWithRequired:
    """
    Evaluate requirements from metadata specification.
    
    Args:
        always: If True, consider everything satisfied
        has_local_bin: Function to check local binary availability
        local_platform: Current OS platform
        is_env_satisfied: Function to check env var status
        is_config_satisfied: Function to check config file existence
        metadata: Optional requirements metadata
        has_remote_bin: Optional remote binary checker
        has_remote_any_bin: Optional remote any-binary checker
        remote_platforms: Optional remote platform list
    
    Returns:
        Extended evaluation result with full requirements spec
    """
    requires = metadata.requires if metadata else None
    required = Requirements(
        bins=requires.get("bins", []) if requires and "bins" in requires else [],
        any_bins=requires.get("any_bins", []) if requires and "any_bins" in requires else [],
        env=requires.get("env", []) if requires and "env" in requires else [],
        config=requires.get("config", []) if requires and "config" in requires else [],
        os=metadata.os if metadata and metadata.os else [],
    )
    
    result = evaluate_requirements(
        always=always,
        required=required,
        has_local_bin=has_local_bin,
        local_platform=local_platform,
        is_env_satisfied=is_env_satisfied,
        is_config_satisfied=is_config_satisfied,
        has_remote_bin=has_remote_bin,
        has_remote_any_bin=has_remote_any_bin,
        remote_platforms=remote_platforms,
    )
    
    return RequirementsEvaluationWithRequired(
        required=required,
        missing=result.missing,
        eligible=result.eligible,
        config_checks=result.config_checks,
    )


def evaluate_requirements_from_metadata_with_remote(
    always: bool,
    has_local_bin: Callable[[str], bool],
    local_platform: str,
    is_env_satisfied: Callable[[str], bool],
    is_config_satisfied: Callable[[str], bool],
    metadata: Optional[RequirementsMetadata] = None,
    remote: Optional[RequirementRemote] = None,
) -> RequirementsEvaluationWithRequired:
    """
    Evaluate requirements with remote capability information.
    
    Convenience wrapper that extracts remote capabilities from a RequirementRemote object.
    """
    return evaluate_requirements_from_metadata(
        always=always,
        has_local_bin=has_local_bin,
        local_platform=local_platform,
        is_env_satisfied=is_env_satisfied,
        is_config_satisfied=is_config_satisfied,
        metadata=metadata,
        has_remote_bin=remote.has_bin if remote else None,
        has_remote_any_bin=remote.has_any_bin if remote else None,
        remote_platforms=remote.platforms if remote else None,
    )
