from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvironmentExitSessionActionDefinition(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The environment ID."""


class EnvironmentExitSessionActionDefinitionDict(TypedDict):
    environment_id: str
