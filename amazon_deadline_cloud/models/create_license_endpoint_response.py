from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateLicenseEndpointResponse(SdkBaseModel):
    license_endpoint_id: str = Field(alias="licenseEndpointId")
    """The license endpoint ID."""


class CreateLicenseEndpointResponseDict(TypedDict):
    license_endpoint_id: str
