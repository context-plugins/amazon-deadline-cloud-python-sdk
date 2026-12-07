from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.blocked_reason import BlockedReasonOrStr
from .enums.default_budget_action import DefaultBudgetActionOrStr
from .enums.status_aws_deadline_cloud_queues_api import StatusAwsDeadlineCloudQueuesApiOrStr
from .job_attachment_settings import JobAttachmentSettings, JobAttachmentSettingsDict
from .job_run_as_user import JobRunAsUser, JobRunAsUserDict
from .scheduling_configuration import SchedulingConfiguration, SchedulingConfigurationDict


class GetQueueResponse(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID for the queue."""

    queue_id: str = Field(alias="queueId")
    """The queue ID."""

    display_name: str = Field(alias="displayName")
    """The display name of the queue. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    status: StatusAwsDeadlineCloudQueuesApiOrStr
    """The status of the queue. ACTIVE–The queue is active. SCHEDULING–The queue is scheduling. SCHEDULING_BLOCKED–The
    queue scheduling is blocked. See the provided reason."""

    default_budget_action: DefaultBudgetActionOrStr = Field(alias="defaultBudgetAction")
    """The default action taken on a queue if a budget wasn't configured."""

    blocked_reason: Optional[BlockedReasonOrStr] = Field(default=UNSET, alias="blockedReason")
    """The reason the queue was blocked."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    description: Optional[str] = UNSET
    """The description of the queue. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    job_attachment_settings: Optional[JobAttachmentSettings] = Field(default=UNSET, alias="jobAttachmentSettings")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN."""

    required_file_system_location_names: Optional[list[str]] = Field(
        default=UNSET, alias="requiredFileSystemLocationNames"
    )
    """A list of the required file system location names in the queue."""

    allowed_storage_profile_ids: Optional[list[str]] = Field(default=UNSET, alias="allowedStorageProfileIds")
    """The storage profile IDs for the queue."""

    job_run_as_user: Optional[JobRunAsUser] = Field(default=UNSET, alias="jobRunAsUser")
    scheduling_configuration: Optional[SchedulingConfiguration] = Field(default=UNSET, alias="schedulingConfiguration")
    """Exactly one member is set."""


class GetQueueResponseDict(TypedDict):
    farm_id: str
    queue_id: str
    display_name: str
    status: StatusAwsDeadlineCloudQueuesApiOrStr
    default_budget_action: DefaultBudgetActionOrStr
    blocked_reason: NotRequired[BlockedReasonOrStr]
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    description: NotRequired[str]
    job_attachment_settings: NotRequired[JobAttachmentSettingsDict]
    role_arn: NotRequired[str]
    required_file_system_location_names: NotRequired[list[str]]
    allowed_storage_profile_ids: NotRequired[list[str]]
    job_run_as_user: NotRequired[JobRunAsUserDict]
    scheduling_configuration: NotRequired[SchedulingConfigurationDict]
