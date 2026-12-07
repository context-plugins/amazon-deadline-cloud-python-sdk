from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step_dependency import StepDependency, StepDependencyDict


class ListStepDependenciesResponse(SdkBaseModel):
    dependencies: list[StepDependency]
    """The dependencies on the list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If Deadline Cloud returns nextToken, then there are more results available. The value of nextToken is a unique
    pagination token for each page. To retrieve the next page, call the operation again using the returned token. Keep
    all other arguments unchanged. If no results remain, then nextToken is set to null. Each pagination token expires
    after 24 hours. If you provide a token that isn't valid, then you receive an HTTP 400 ValidationException error."""


class ListStepDependenciesResponseDict(TypedDict):
    dependencies: list[StepDependencyDict]
    next_token: NotRequired[str]
