from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_sort_expression import FieldSortExpression, FieldSortExpressionDict
from .parameter_sort_expression import ParameterSortExpression, ParameterSortExpressionDict
from .user_jobs_first import UserJobsFirst, UserJobsFirstDict


class SearchSortExpression(SdkBaseModel):
    """Exactly one member is set."""

    user_jobs_first: Optional[UserJobsFirst] = Field(default=UNSET, alias="userJobsFirst")
    field_sort: Optional[FieldSortExpression] = Field(default=UNSET, alias="fieldSort")
    parameter_sort: Optional[ParameterSortExpression] = Field(default=UNSET, alias="parameterSort")


class SearchSortExpressionDict(TypedDict):
    user_jobs_first: NotRequired[UserJobsFirstDict]
    field_sort: NotRequired[FieldSortExpressionDict]
    parameter_sort: NotRequired[ParameterSortExpressionDict]
