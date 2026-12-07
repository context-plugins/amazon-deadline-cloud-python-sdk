from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvironmentEnterSessionActionDefinition(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The environment ID."""


class EnvironmentEnterSessionActionDefinitionDict(TypedDict):
    environment_id: str
