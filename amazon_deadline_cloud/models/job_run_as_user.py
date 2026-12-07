from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.run_as import RunAsOrStr
from .posix_user import PosixUser, PosixUserDict
from .windows_user import WindowsUser, WindowsUserDict


class JobRunAsUser(SdkBaseModel):
    posix: Optional[PosixUser] = UNSET
    windows: Optional[WindowsUser] = UNSET
    run_as: RunAsOrStr = Field(alias="runAs")
    """Specifies whether the job should run using the queue's system user or if the job should run using the worker
    agent system user."""


class JobRunAsUserDict(TypedDict):
    posix: NotRequired[PosixUserDict]
    windows: NotRequired[WindowsUserDict]
    run_as: RunAsOrStr
