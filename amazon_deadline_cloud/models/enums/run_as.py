from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RunAs(str, Enum):
    """Specifies whether the job should run using the queue's system user or if the job should run using the worker
    agent system user."""

    QUEUE_CONFIGURED_USER = "QUEUE_CONFIGURED_USER"
    WORKER_AGENT_USER = "WORKER_AGENT_USER"

    __str__ = str.__str__


RunAsOrStr: TypeAlias = Annotated[RunAs | str, open_enum_validator(RunAs)]
