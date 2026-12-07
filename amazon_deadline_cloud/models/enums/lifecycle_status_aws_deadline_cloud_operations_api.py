from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusAwsDeadlineCloudOperationsApi(str, Enum):
    """The life cycle status of the job."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    CREATE_COMPLETE = "CREATE_COMPLETE"
    UPLOAD_IN_PROGRESS = "UPLOAD_IN_PROGRESS"
    UPLOAD_FAILED = "UPLOAD_FAILED"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


LifecycleStatusAwsDeadlineCloudOperationsApiOrStr: TypeAlias = Annotated[
    LifecycleStatusAwsDeadlineCloudOperationsApi | str,
    open_enum_validator(LifecycleStatusAwsDeadlineCloudOperationsApi),
]
