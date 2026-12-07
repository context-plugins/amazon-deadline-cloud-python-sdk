from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStepDependency(str, Enum):
    """The step dependency status."""

    RESOLVED = "RESOLVED"
    UNRESOLVED = "UNRESOLVED"

    __str__ = str.__str__


StatusStepDependencyOrStr: TypeAlias = Annotated[StatusStepDependency | str, open_enum_validator(StatusStepDependency)]
