"""
Astreya Core Configuration

This file defines global runtime configuration flags.
Any change here is considered an architectural decision.
"""

# ======================================================
# General runtime flags
# ======================================================

# Debug mode
# True  — development, profiling, diagnostics allowed
# False — production-like behavior
DEBUG = True


# ======================================================
# Memory subsystem control
# ======================================================

# MEMORY_MODE defines how (and if) system memory is used.
#
# Allowed values:
#   "ARCHIVED" — memory is frozen and must NOT be accessed (C3 stage)
#   "ACTIVE"   — memory is enabled (future stages C4+)
#
# Any other value is considered a configuration error.
#
# IMPORTANT:
# At C3 stage, memory MUST remain archived to guarantee:
# - deterministic behavior
# - reproducible tests
# - absence of hidden state
#
MEMORY_MODE = "ARCHIVED"


# ======================================================
# Hard safety checks (paranoid by design)
# ======================================================

_ALLOWED_MEMORY_MODES = {"ARCHIVED", "ACTIVE"}

if MEMORY_MODE not in _ALLOWED_MEMORY_MODES:
    raise RuntimeError(
        f"Invalid MEMORY_MODE: {MEMORY_MODE}. "
        f"Allowed values: {_ALLOWED_MEMORY_MODES}"
    )


def assert_memory_usage_allowed():
    """
    This function must be called before ANY memory initialization.

    It enforces architectural constraints of the current stage.
    """
    if MEMORY_MODE == "ARCHIVED":
        raise RuntimeError(
            "Memory usage is forbidden: memory is archived at C3 stage."
        )
