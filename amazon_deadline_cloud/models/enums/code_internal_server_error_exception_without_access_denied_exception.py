from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInternalServerErrorExceptionWithoutAccessDeniedException(str, Enum):
    """The error code."""

    INTERNAL_SERVER_ERROR_EXCEPTION = "InternalServerErrorException"
    RESOURCE_NOT_FOUND_EXCEPTION = "ResourceNotFoundException"
    VALIDATION_EXCEPTION = "ValidationException"

    __str__ = str.__str__


CodeInternalServerErrorExceptionWithoutAccessDeniedExceptionOrStr: TypeAlias = Annotated[
    CodeInternalServerErrorExceptionWithoutAccessDeniedException | str,
    open_enum_validator(CodeInternalServerErrorExceptionWithoutAccessDeniedException),
]
