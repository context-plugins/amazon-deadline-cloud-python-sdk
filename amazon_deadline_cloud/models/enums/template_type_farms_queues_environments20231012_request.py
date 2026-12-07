from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypeFarmsQueuesEnvironments20231012Request(str, Enum):
    """The template's file type, JSON or YAML."""

    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


TemplateTypeFarmsQueuesEnvironments20231012RequestOrStr: TypeAlias = Annotated[
    TemplateTypeFarmsQueuesEnvironments20231012Request | str,
    open_enum_validator(TemplateTypeFarmsQueuesEnvironments20231012Request),
]
