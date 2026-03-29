"""Shared utilities package for OpenClaw."""

from .string_normalization import (
    normalize_string_entries,
    normalize_string_entries_lower,
    normalize_hyphen_slug,
    normalize_at_hash_slug,
)
from .requirements import (
    Requirements,
    RequirementConfigCheck,
    RequirementsMetadata,
    RequirementRemote,
    RequirementsEvaluationResult,
    RequirementsEvaluationWithRequired,
    resolve_missing_bins,
    resolve_missing_any_bins,
    resolve_missing_os,
    resolve_missing_env,
    build_config_checks,
    evaluate_requirements,
    evaluate_requirements_from_metadata,
    evaluate_requirements_from_metadata_with_remote,
)

__all__ = [
    # String normalization
    "normalize_string_entries",
    "normalize_string_entries_lower",
    "normalize_hyphen_slug",
    "normalize_at_hash_slug",
    # Requirements
    "Requirements",
    "RequirementConfigCheck",
    "RequirementsMetadata",
    "RequirementRemote",
    "RequirementsEvaluationResult",
    "RequirementsEvaluationWithRequired",
    "resolve_missing_bins",
    "resolve_missing_any_bins",
    "resolve_missing_os",
    "resolve_missing_env",
    "build_config_checks",
    "evaluate_requirements",
    "evaluate_requirements_from_metadata",
    "evaluate_requirements_from_metadata_with_remote",
]
