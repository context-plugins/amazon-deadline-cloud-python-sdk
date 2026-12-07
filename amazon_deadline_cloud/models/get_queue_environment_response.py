from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.template_type import TemplateTypeOrStr


class GetQueueEnvironmentResponse(SdkBaseModel):
    queue_environment_id: str = Field(alias="queueEnvironmentId")
    """The queue environment ID."""

    name: str
    """The name of the queue environment."""

    priority: int
    """The priority of the queue environment."""

    template_type: TemplateTypeOrStr = Field(alias="templateType")
    """The type of template for the queue environment."""

    template: str
    """The template for the queue environment."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource.&gt;"""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class GetQueueEnvironmentResponseDict(TypedDict):
    queue_environment_id: str
    name: str
    priority: int
    template_type: TemplateTypeOrStr
    template: str
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
