from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagPropagationMode(str, Enum):
    """The tag propagation mode for the customer managed fleet."""

    NO_PROPAGATION = "NO_PROPAGATION"
    PROPAGATE_TAGS_TO_WORKERS_AT_LAUNCH = "PROPAGATE_TAGS_TO_WORKERS_AT_LAUNCH"

    __str__ = str.__str__


TagPropagationModeOrStr: TypeAlias = Annotated[TagPropagationMode | str, open_enum_validator(TagPropagationMode)]
