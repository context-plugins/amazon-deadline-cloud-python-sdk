from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInternalServerErrorExceptionConflictException(str, Enum):
    """The error code."""

    CONFLICT_EXCEPTION = "ConflictException"
    INTERNAL_SERVER_ERROR_EXCEPTION = "InternalServerErrorException"
    RESOURCE_NOT_FOUND_EXCEPTION = "ResourceNotFoundException"
    VALIDATION_EXCEPTION = "ValidationException"
    ACCESS_DENIED_EXCEPTION = "AccessDeniedException"
    THROTTLING_EXCEPTION = "ThrottlingException"

    __str__ = str.__str__


CodeInternalServerErrorExceptionConflictExceptionOrStr: TypeAlias = Annotated[
    CodeInternalServerErrorExceptionConflictException | str,
    open_enum_validator(CodeInternalServerErrorExceptionConflictException),
]
