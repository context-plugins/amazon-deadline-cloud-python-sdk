from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .job_entity_identifiers_union import JobEntityIdentifiersUnion, JobEntityIdentifiersUnionDict


class FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request(SdkBaseModel):
    identifiers: list[JobEntityIdentifiersUnion]
    """The job identifiers to include within the job entity batch details."""


class FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict(TypedDict):
    identifiers: list[JobEntityIdentifiersUnionDict]
