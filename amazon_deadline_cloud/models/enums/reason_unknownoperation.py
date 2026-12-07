from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonUnknownoperation(str, Enum):
    """The reason that the request failed validation."""

    UNKNOWN_OPERATION = "UNKNOWN_OPERATION"
    CANNOT_PARSE = "CANNOT_PARSE"
    FIELD_VALIDATION_FAILED = "FIELD_VALIDATION_FAILED"
    OTHER = "OTHER"

    __str__ = str.__str__


ReasonUnknownoperationOrStr: TypeAlias = Annotated[
    ReasonUnknownoperation | str, open_enum_validator(ReasonUnknownoperation)
]
