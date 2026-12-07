from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobParameter(SdkBaseModel):
    """Exactly one member is set."""

    int_: Optional[str] = Field(default=UNSET, alias="int")
    """A signed integer represented as a string."""

    float_: Optional[str] = Field(default=UNSET, alias="float")
    """A double precision IEEE-754 floating point number represented as a string."""

    string: Optional[str] = UNSET
    """A UTF-8 string."""

    path: Optional[str] = UNSET
    """A file system path represented as a string."""

    bool_: Optional[str] = Field(default=UNSET, alias="bool")
    """A boolean value represented as a string. Accepted values are true, false, yes, no, on, off, 1, and 0,
    case-insensitive."""

    range_expr: Optional[str] = Field(default=UNSET, alias="rangeExpr")
    """An Open Job Description range expression represented as a string, such as 1-10:2."""

    string_list: Optional[list[str]] = Field(default=UNSET, alias="stringList")
    """A list of UTF-8 strings."""

    path_list: Optional[list[str]] = Field(default=UNSET, alias="pathList")
    """A list of file system paths, each represented as a string."""

    int_list: Optional[list[str]] = Field(default=UNSET, alias="intList")
    """A list of signed integers, each represented as a string."""

    float_list: Optional[list[str]] = Field(default=UNSET, alias="floatList")
    """A list of double precision IEEE-754 floating point numbers, each represented as a string."""

    bool_list: Optional[list[str]] = Field(default=UNSET, alias="boolList")
    """A list of boolean values, each represented as a string."""

    int_list_list: Optional[list[list[str]]] = Field(default=UNSET, alias="intListList")
    """A list of lists of signed integers, each represented as a string."""


class JobParameterDict(TypedDict):
    int_: NotRequired[str]
    float_: NotRequired[str]
    string: NotRequired[str]
    path: NotRequired[str]
    bool_: NotRequired[str]
    range_expr: NotRequired[str]
    string_list: NotRequired[list[str]]
    path_list: NotRequired[list[str]]
    int_list: NotRequired[list[str]]
    float_list: NotRequired[list[str]]
    bool_list: NotRequired[list[str]]
    int_list_list: NotRequired[list[list[str]]]
