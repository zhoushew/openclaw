"""
OpenClaw - Multi-channel AI gateway with extensible messaging integrations

This is a Python rewrite of the OpenClaw project.
"""

__version__ = "2026.2.23"
__author__ = "OpenClaw Team"

from openclaw.shared import (
    # String normalization
    normalize_string_entries,
    normalize_string_entries_lower,
    normalize_hyphen_slug,
    normalize_at_hash_slug,
    # Requirements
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

from openclaw.logging import (
    LogLevel,
    get_log_level_from_env,
    SubsystemLogger,
    get_subsystem_logger,
    redact_identifiers,
    ConsoleCapture,
    enable_console_capture,
    disable_console_capture,
    setup_logging,
    format_timestamp,
)

from openclaw.infra import (
    normalize_env,
    load_dotenv,
    ensure_binary,
    ensure_openclaw_cli_on_path,
    PortInUseError,
    describe_port_owner,
    ensure_port_available,
    handle_port_error,
    assert_supported_runtime,
    is_main_module,
    format_uncaught_error,
    install_unhandled_rejection_handler,
    get_platform,
    get_temp_dir,
    ensure_directory,
)

__all__ = [
    # Version info
    "__version__",
    "__author__",
    # Shared utilities
    "normalize_string_entries",
    "normalize_string_entries_lower",
    "normalize_hyphen_slug",
    "normalize_at_hash_slug",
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
    # Logging
    "LogLevel",
    "get_log_level_from_env",
    "SubsystemLogger",
    "get_subsystem_logger",
    "redact_identifiers",
    "ConsoleCapture",
    "enable_console_capture",
    "disable_console_capture",
    "setup_logging",
    "format_timestamp",
    # Infrastructure
    "normalize_env",
    "load_dotenv",
    "ensure_binary",
    "ensure_openclaw_cli_on_path",
    "PortInUseError",
    "describe_port_owner",
    "ensure_port_available",
    "handle_port_error",
    "assert_supported_runtime",
    "is_main_module",
    "format_uncaught_error",
    "install_unhandled_rejection_handler",
    "get_platform",
    "get_temp_dir",
    "ensure_directory",
]
