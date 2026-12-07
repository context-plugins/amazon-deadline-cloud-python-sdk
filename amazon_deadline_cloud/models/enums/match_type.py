from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchType(str, Enum):
    """Specifies how Deadline Cloud matches your search term in the results. If you don't specify a matchType the
    default is FUZZY_MATCH. FUZZY_MATCH - Matches if a portion of the search term is found in the result. CONTAINS -
    Matches if the exact search term is contained in the result."""

    FUZZY_MATCH = "FUZZY_MATCH"
    CONTAINS = "CONTAINS"

    __str__ = str.__str__


MatchTypeOrStr: TypeAlias = Annotated[MatchType | str, open_enum_validator(MatchType)]
