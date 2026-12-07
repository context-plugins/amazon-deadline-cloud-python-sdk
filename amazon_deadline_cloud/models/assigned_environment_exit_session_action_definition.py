from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssignedEnvironmentExitSessionActionDefinition(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The environment ID of the assigned environment when exiting a session."""


class AssignedEnvironmentExitSessionActionDefinitionDict(TypedDict):
    environment_id: str
