from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsDeadlineCloudOperationsApi(str, Enum):
    """The data type of the parameter."""

    INT = "INT"
    FLOAT = "FLOAT"
    STRING = "STRING"
    PATH = "PATH"
    CHUNK_INT = "CHUNK_INT"

    __str__ = str.__str__


TypeAwsDeadlineCloudOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsDeadlineCloudOperationsApi | str, open_enum_validator(TypeAwsDeadlineCloudOperationsApi)
]
