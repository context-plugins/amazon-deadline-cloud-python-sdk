from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012Request(str, Enum):
    """The template type to update."""

    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestOrStr: TypeAlias = Annotated[
    TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012Request | str,
    open_enum_validator(TemplateTypeFarmsQueuesEnvironmentsQueueEnvironmentId20231012Request),
]
