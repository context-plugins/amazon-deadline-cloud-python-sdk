from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_step_dependency import StatusStepDependencyOrStr


class StepDependency(SdkBaseModel):
    step_id: str = Field(alias="stepId")
    """The step ID."""

    status: StatusStepDependencyOrStr
    """The step dependency status."""


class StepDependencyDict(TypedDict):
    step_id: str
    status: StatusStepDependencyOrStr
