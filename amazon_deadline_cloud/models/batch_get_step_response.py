from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_step_error import BatchGetStepError, BatchGetStepErrorDict
from .batch_get_step_item import BatchGetStepItem, BatchGetStepItemDict


class BatchGetStepResponse(SdkBaseModel):
    steps: list[BatchGetStepItem]
    """A list of steps that were successfully retrieved."""

    errors: list[BatchGetStepError]
    """A list of errors for steps that could not be retrieved."""


class BatchGetStepResponseDict(TypedDict):
    steps: list[BatchGetStepItemDict]
    errors: list[BatchGetStepErrorDict]
