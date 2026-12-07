from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_step_identifier import BatchGetStepIdentifier, BatchGetStepIdentifierDict


class BatchGetStep20231012Request(SdkBaseModel):
    identifiers: list[BatchGetStepIdentifier]
    """The list of step identifiers to retrieve. You can specify up to 100 identifiers per request."""


class BatchGetStep20231012RequestDict(TypedDict):
    identifiers: list[BatchGetStepIdentifierDict]
