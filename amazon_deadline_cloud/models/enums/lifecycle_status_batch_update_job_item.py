from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusBatchUpdateJobItem(str, Enum):
    """The status of a job in its lifecycle. When you change the status of the job to ARCHIVED, the job can't be
    scheduled or archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be
    recovered."""

    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


LifecycleStatusBatchUpdateJobItemOrStr: TypeAlias = Annotated[
    LifecycleStatusBatchUpdateJobItem | str, open_enum_validator(LifecycleStatusBatchUpdateJobItem)
]
