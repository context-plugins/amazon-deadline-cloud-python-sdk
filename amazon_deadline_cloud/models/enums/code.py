from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """The error code."""

    ACCESS_DENIED_EXCEPTION = "AccessDeniedException"
    INTERNAL_SERVER_EXCEPTION = "InternalServerException"
    VALIDATION_EXCEPTION = "ValidationException"
    RESOURCE_NOT_FOUND_EXCEPTION = "ResourceNotFoundException"
    MAX_PAYLOAD_SIZE_EXCEEDED = "MaxPayloadSizeExceeded"
    CONFLICT_EXCEPTION = "ConflictException"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
