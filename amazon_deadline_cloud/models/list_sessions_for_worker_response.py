from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .worker_session_summary import WorkerSessionSummary, WorkerSessionSummaryDict


class ListSessionsForWorkerResponse(SdkBaseModel):
    sessions: list[WorkerSessionSummary]
    """The sessions in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null to start from the beginning."""


class ListSessionsForWorkerResponseDict(TypedDict):
    sessions: list[WorkerSessionSummaryDict]
    next_token: NotRequired[str]
