from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetLifecycleStatusAwsDeadlineCloudSessionsApi(str, Enum):
    """The life cycle status with which the session started."""

    ENDED = "ENDED"

    __str__ = str.__str__


TargetLifecycleStatusAwsDeadlineCloudSessionsApiOrStr: TypeAlias = Annotated[
    TargetLifecycleStatusAwsDeadlineCloudSessionsApi | str,
    open_enum_validator(TargetLifecycleStatusAwsDeadlineCloudSessionsApi),
]
