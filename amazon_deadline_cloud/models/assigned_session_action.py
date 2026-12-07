from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .assigned_session_action_definition import AssignedSessionActionDefinition, AssignedSessionActionDefinitionDict


class AssignedSessionAction(SdkBaseModel):
    session_action_id: str = Field(alias="sessionActionId")
    """The session action ID for the assigned session."""

    definition: AssignedSessionActionDefinition
    """Exactly one member is set."""


class AssignedSessionActionDict(TypedDict):
    session_action_id: str
    definition: AssignedSessionActionDefinitionDict
