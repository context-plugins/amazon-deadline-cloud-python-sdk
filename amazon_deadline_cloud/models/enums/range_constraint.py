from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RangeConstraint(str, Enum):
    """Specifies whether the chunked ranges must be contiguous or can have gaps between them."""

    CONTIGUOUS = "CONTIGUOUS"
    NONCONTIGUOUS = "NONCONTIGUOUS"

    __str__ = str.__str__


RangeConstraintOrStr: TypeAlias = Annotated[RangeConstraint | str, open_enum_validator(RangeConstraint)]
