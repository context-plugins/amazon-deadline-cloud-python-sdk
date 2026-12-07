from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssignedEnvironmentEnterSessionActionDefinition(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The environment ID of the assigned environment at the start of a session."""


class AssignedEnvironmentEnterSessionActionDefinitionDict(TypedDict):
    environment_id: str
