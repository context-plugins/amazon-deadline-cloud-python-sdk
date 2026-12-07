from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_details_job_attachment_settings import JobDetailsJobAttachmentSettings, JobDetailsJobAttachmentSettingsDict
from .job_parameter import JobParameter, JobParameterDict
from .job_run_as_user import JobRunAsUser, JobRunAsUserDict
from .path_mapping_rule import PathMappingRule, PathMappingRuleDict


class JobDetailsEntity(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    job_attachment_settings: Optional[JobDetailsJobAttachmentSettings] = Field(
        default=UNSET, alias="jobAttachmentSettings"
    )
    job_run_as_user: Optional[JobRunAsUser] = Field(default=UNSET, alias="jobRunAsUser")
    log_group_name: str = Field(alias="logGroupName")
    """The log group name."""

    queue_role_arn: Optional[str] = Field(default=UNSET, alias="queueRoleArn")
    """The queue role ARN."""

    parameters: Optional[dict[str, JobParameter]] = UNSET
    """The parameters."""

    schema_version: str = Field(alias="schemaVersion")
    """The schema version."""

    extensions: Optional[list[str]] = UNSET
    """The Open Job Description extensions that the job template uses. This value is used by the worker agent."""

    path_mapping_rules: Optional[list[PathMappingRule]] = Field(default=UNSET, alias="pathMappingRules")
    """The path mapping rules."""


class JobDetailsEntityDict(TypedDict):
    job_id: str
    job_attachment_settings: NotRequired[JobDetailsJobAttachmentSettingsDict]
    job_run_as_user: NotRequired[JobRunAsUserDict]
    log_group_name: str
    queue_role_arn: NotRequired[str]
    parameters: NotRequired[dict[str, JobParameterDict]]
    schema_version: str
    extensions: NotRequired[list[str]]
    path_mapping_rules: NotRequired[list[PathMappingRuleDict]]
