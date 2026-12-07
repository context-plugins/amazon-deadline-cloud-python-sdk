from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssignedSyncInputJobAttachmentsSessionActionDefinition(SdkBaseModel):
    step_id: Optional[str] = Field(default=UNSET, alias="stepId")
    """The step ID for the assigned sync input job attachments session action."""


class AssignedSyncInputJobAttachmentsSessionActionDefinitionDict(TypedDict):
    step_id: NotRequired[str]
