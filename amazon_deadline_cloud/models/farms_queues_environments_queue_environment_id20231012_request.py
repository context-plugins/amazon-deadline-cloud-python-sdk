from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.template_type_farms_queues_environments_queue_environment_id20231012_request import (
    TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestOrStr,
)


class FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request(SdkBaseModel):
    priority: Optional[int] = UNSET
    """The priority to update."""

    template_type: Optional[TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestOrStr] = Field(
        default=UNSET, alias="templateType"
    )
    """The template type to update."""

    template: Optional[str] = UNSET
    """The template to update."""


class FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict(TypedDict):
    priority: NotRequired[int]
    template_type: NotRequired[TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestOrStr]
    template: NotRequired[str]
