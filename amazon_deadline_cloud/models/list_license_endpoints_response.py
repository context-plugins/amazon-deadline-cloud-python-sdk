from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_endpoint_summary import LicenseEndpointSummary, LicenseEndpointSummaryDict


class ListLicenseEndpointsResponse(SdkBaseModel):
    license_endpoints: list[LicenseEndpointSummary] = Field(alias="licenseEndpoints")
    """The license endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If Deadline Cloud returns nextToken, then there are more results available. The value of nextToken is a unique
    pagination token for each page. To retrieve the next page, call the operation again using the returned token. Keep
    all other arguments unchanged. If no results remain, then nextToken is set to null. Each pagination token expires
    after 24 hours. If you provide a token that isn't valid, then you receive an HTTP 400 ValidationException error."""


class ListLicenseEndpointsResponseDict(TypedDict):
    license_endpoints: list[LicenseEndpointSummaryDict]
    next_token: NotRequired[str]
