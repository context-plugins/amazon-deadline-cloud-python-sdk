from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStepConsumer(str, Enum):
    """The step consumer status."""

    RESOLVED = "RESOLVED"
    UNRESOLVED = "UNRESOLVED"

    __str__ = str.__str__


StatusStepConsumerOrStr: TypeAlias = Annotated[StatusStepConsumer | str, open_enum_validator(StatusStepConsumer)]
