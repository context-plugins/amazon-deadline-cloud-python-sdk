from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvironmentExitSessionActionDefinitionSummary(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The environment ID."""


class EnvironmentExitSessionActionDefinitionSummaryDict(TypedDict):
    environment_id: str
