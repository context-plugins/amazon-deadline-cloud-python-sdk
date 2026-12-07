from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_budget_action_farms_queues20231012_request import DefaultBudgetActionFarmsQueues20231012RequestOrStr
from .job_attachment_settings import JobAttachmentSettings, JobAttachmentSettingsDict
from .job_run_as_user import JobRunAsUser, JobRunAsUserDict
from .scheduling_configuration import SchedulingConfiguration, SchedulingConfigurationDict


class FarmsQueues20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The display name of the queue. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the queue. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    default_budget_action: Optional[DefaultBudgetActionFarmsQueues20231012RequestOrStr] = Field(
        default=UNSET, alias="defaultBudgetAction"
    )
    """The default action to take on a queue if a budget isn't configured."""

    job_attachment_settings: Optional[JobAttachmentSettings] = Field(default=UNSET, alias="jobAttachmentSettings")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN that workers will use while running jobs for this queue."""

    job_run_as_user: Optional[JobRunAsUser] = Field(default=UNSET, alias="jobRunAsUser")
    required_file_system_location_names: Optional[list[str]] = Field(
        default=UNSET, alias="requiredFileSystemLocationNames"
    )
    """The file system location name to include in the queue."""

    allowed_storage_profile_ids: Optional[list[str]] = Field(default=UNSET, alias="allowedStorageProfileIds")
    """The storage profile IDs to include in the queue."""

    tags: Optional[dict[str, str]] = UNSET
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be
    empty strings."""

    scheduling_configuration: Optional[SchedulingConfiguration] = Field(default=UNSET, alias="schedulingConfiguration")
    """Exactly one member is set."""


class FarmsQueues20231012RequestDict(TypedDict):
    display_name: str
    description: NotRequired[str]
    default_budget_action: NotRequired[DefaultBudgetActionFarmsQueues20231012RequestOrStr]
    job_attachment_settings: NotRequired[JobAttachmentSettingsDict]
    role_arn: NotRequired[str]
    job_run_as_user: NotRequired[JobRunAsUserDict]
    required_file_system_location_names: NotRequired[list[str]]
    allowed_storage_profile_ids: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
    scheduling_configuration: NotRequired[SchedulingConfigurationDict]
