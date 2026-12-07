from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonServicequotaexceededexception(str, Enum):
    """A string that describes the reason the quota was exceeded."""

    SERVICE_QUOTA_EXCEEDED_EXCEPTION = "SERVICE_QUOTA_EXCEEDED_EXCEPTION"
    KMS_KEY_LIMIT_EXCEEDED = "KMS_KEY_LIMIT_EXCEEDED"
    DEPENDENCY_LIMIT_EXCEEDED = "DEPENDENCY_LIMIT_EXCEEDED"

    __str__ = str.__str__


ReasonServicequotaexceededexceptionOrStr: TypeAlias = Annotated[
    ReasonServicequotaexceededexception | str, open_enum_validator(ReasonServicequotaexceededexception)
]
