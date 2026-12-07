from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvironmentEnterSessionActionDefinitionSummary(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The environment ID."""


class EnvironmentEnterSessionActionDefinitionSummaryDict(TypedDict):
    environment_id: str
