from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.template_type_farms_queues_environments20231012_request import (
    TemplateTypeFarmsQueuesEnvironments20231012RequestOrStr,
)


class FarmsQueuesEnvironments20231012Request(SdkBaseModel):
    priority: int
    """Sets the priority of the environments in the queue from 0 to 10,000, where 0 is the highest priority (activated
    first and deactivated last). If two environments share the same priority value, the environment created first takes
    higher priority."""

    template_type: TemplateTypeFarmsQueuesEnvironments20231012RequestOrStr = Field(alias="templateType")
    """The template's file type, JSON or YAML."""

    template: str
    """The environment template to use in the queue."""


class FarmsQueuesEnvironments20231012RequestDict(TypedDict):
    priority: int
    template_type: TemplateTypeFarmsQueuesEnvironments20231012RequestOrStr
    template: str
