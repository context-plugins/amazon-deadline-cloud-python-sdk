from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step_parameter import StepParameter, StepParameterDict


class ParameterSpace(SdkBaseModel):
    parameters: list[StepParameter]
    """The parameters to search for."""

    combination: Optional[str] = UNSET
    """The combination expression to use in the search."""


class ParameterSpaceDict(TypedDict):
    parameters: list[StepParameterDict]
    combination: NotRequired[str]
