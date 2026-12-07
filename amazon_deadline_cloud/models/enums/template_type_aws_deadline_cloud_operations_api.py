from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypeAwsDeadlineCloudOperationsApi(str, Enum):
    """The format of the job template, either JSON or YAML."""

    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


TemplateTypeAwsDeadlineCloudOperationsApiOrStr: TypeAlias = Annotated[
    TemplateTypeAwsDeadlineCloudOperationsApi | str, open_enum_validator(TemplateTypeAwsDeadlineCloudOperationsApi)
]
