from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DependencyCounts(SdkBaseModel):
    dependencies_resolved: int = Field(alias="dependenciesResolved")
    """The number of resolved dependencies."""

    dependencies_unresolved: int = Field(alias="dependenciesUnresolved")
    """The number of unresolved dependencies."""

    consumers_resolved: int = Field(alias="consumersResolved")
    """The number of consumers resolved."""

    consumers_unresolved: int = Field(alias="consumersUnresolved")
    """The number of unresolved consumers."""


class DependencyCountsDict(TypedDict):
    dependencies_resolved: int
    dependencies_unresolved: int
    consumers_resolved: int
    consumers_unresolved: int
