from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInternalServerErrorException(str, Enum):
    """The error code."""

    INTERNAL_SERVER_ERROR_EXCEPTION = "InternalServerErrorException"
    RESOURCE_NOT_FOUND_EXCEPTION = "ResourceNotFoundException"
    VALIDATION_EXCEPTION = "ValidationException"
    ACCESS_DENIED_EXCEPTION = "AccessDeniedException"
    THROTTLING_EXCEPTION = "ThrottlingException"

    __str__ = str.__str__


CodeInternalServerErrorExceptionOrStr: TypeAlias = Annotated[
    CodeInternalServerErrorException | str, open_enum_validator(CodeInternalServerErrorException)
]
