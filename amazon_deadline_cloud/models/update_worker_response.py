from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_configuration import HostConfiguration, HostConfigurationDict
from .log_configuration import LogConfiguration, LogConfigurationDict


class UpdateWorkerResponse(SdkBaseModel):
    log: Optional[LogConfiguration] = UNSET
    host_configuration: Optional[HostConfiguration] = Field(default=UNSET, alias="hostConfiguration")


class UpdateWorkerResponseDict(TypedDict):
    log: NotRequired[LogConfigurationDict]
    host_configuration: NotRequired[HostConfigurationDict]
