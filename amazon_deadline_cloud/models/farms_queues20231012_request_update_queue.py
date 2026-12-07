from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_budget_action_farms_queues20231012_request_update_queue import (
    DefaultBudgetActionFarmsQueues20231012RequestUpdateQueueOrStr,
)
from .job_attachment_settings import JobAttachmentSettings, JobAttachmentSettingsDict
from .job_run_as_user import JobRunAsUser, JobRunAsUserDict
from .scheduling_configuration import SchedulingConfiguration, SchedulingConfigurationDict


class FarmsQueues20231012RequestUpdateQueue(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the queue to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the queue to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    default_budget_action: Optional[DefaultBudgetActionFarmsQueues20231012RequestUpdateQueueOrStr] = Field(
        default=UNSET, alias="defaultBudgetAction"
    )
    """The default action to take for a queue update if a budget isn't configured."""

    job_attachment_settings: Optional[JobAttachmentSettings] = Field(default=UNSET, alias="jobAttachmentSettings")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN that's used to run jobs from this queue."""

    job_run_as_user: Optional[JobRunAsUser] = Field(default=UNSET, alias="jobRunAsUser")
    required_file_system_location_names_to_add: Optional[list[str]] = Field(
        default=UNSET, alias="requiredFileSystemLocationNamesToAdd"
    )
    """The required file system location names to add to the queue."""

    required_file_system_location_names_to_remove: Optional[list[str]] = Field(
        default=UNSET, alias="requiredFileSystemLocationNamesToRemove"
    )
    """The required file system location names to remove from the queue."""

    allowed_storage_profile_ids_to_add: Optional[list[str]] = Field(
        default=UNSET, alias="allowedStorageProfileIdsToAdd"
    )
    """The storage profile IDs to add."""

    allowed_storage_profile_ids_to_remove: Optional[list[str]] = Field(
        default=UNSET, alias="allowedStorageProfileIdsToRemove"
    )
    """The storage profile ID to remove."""

    scheduling_configuration: Optional[SchedulingConfiguration] = Field(default=UNSET, alias="schedulingConfiguration")
    """Exactly one member is set."""


class FarmsQueues20231012RequestUpdateQueueDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    default_budget_action: NotRequired[DefaultBudgetActionFarmsQueues20231012RequestUpdateQueueOrStr]
    job_attachment_settings: NotRequired[JobAttachmentSettingsDict]
    role_arn: NotRequired[str]
    job_run_as_user: NotRequired[JobRunAsUserDict]
    required_file_system_location_names_to_add: NotRequired[list[str]]
    required_file_system_location_names_to_remove: NotRequired[list[str]]
    allowed_storage_profile_ids_to_add: NotRequired[list[str]]
    allowed_storage_profile_ids_to_remove: NotRequired[list[str]]
    scheduling_configuration: NotRequired[SchedulingConfigurationDict]
