from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypeAwsDeadlineCloudJobsApi(str, Enum):
    """The file type for the job template."""

    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


TemplateTypeAwsDeadlineCloudJobsApiOrStr: TypeAlias = Annotated[
    TemplateTypeAwsDeadlineCloudJobsApi | str, open_enum_validator(TemplateTypeAwsDeadlineCloudJobsApi)
]
