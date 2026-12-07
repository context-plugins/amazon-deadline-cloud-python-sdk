from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskParameterValue(SdkBaseModel):
    """Exactly one member is set."""

    int_: Optional[str] = Field(default=UNSET, alias="int")
    """A signed integer represented as a string."""

    float_: Optional[str] = Field(default=UNSET, alias="float")
    """A double precision IEEE-754 floating point number represented as a string."""

    string: Optional[str] = UNSET
    """A UTF-8 string."""

    path: Optional[str] = UNSET
    """A file system path represented as a string."""

    chunk_int: Optional[str] = Field(default=UNSET, alias="chunkInt")
    """A range (for example 1-10) or selection of specific (for example 1,3,7,8,10) integers represented as a string."""


class TaskParameterValueDict(TypedDict):
    int_: NotRequired[str]
    float_: NotRequired[str]
    string: NotRequired[str]
    path: NotRequired[str]
    chunk_int: NotRequired[str]
