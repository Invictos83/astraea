"""
C2-D.4 — Freeze Marker (passive)

This module declares the existence of the Freeze concept.
It contains no logic, no triggers, and no behavioral impact.

The marker exists to anchor future stages (C3–C5),
where Freeze may acquire semantics, conditions, or agency-driven meaning.

IMPORTANT:
- No condition checks
- No state transitions
- No automatic reactions
"""

from dataclasses import dataclass
from enum import Enum


class FreezeState(Enum):
    NOT_DEFINED = "not_defined"


@dataclass(frozen=True)
class FreezeMarker:
    """
    Passive architectural marker.

    This class must not be used to control execution,
    influence dialog, or block actions.
    """
    state: FreezeState = FreezeState.NOT_DEFINED
