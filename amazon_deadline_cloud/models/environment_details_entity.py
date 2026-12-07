from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentDetailsEntity(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    environment_id: str = Field(alias="environmentId")
    """The environment ID."""

    schema_version: str = Field(alias="schemaVersion")
    """The schema version in the environment."""

    template: dict[str, Any]
    """The template used for the environment."""

    extensions: Optional[list[str]] = UNSET
    """The Open Job Description extensions that the environment uses. This value is used by the worker agent."""

    resolved_symbol_table: Optional[str] = Field(default=UNSET, alias="resolvedSymbolTable")
    """The resolved symbol table for the environment's expressions, serialized as JSON. This value is used by the worker
    agent."""


class EnvironmentDetailsEntityDict(TypedDict):
    job_id: str
    environment_id: str
    schema_version: str
    template: dict[str, Any]
    extensions: NotRequired[list[str]]
    resolved_symbol_table: NotRequired[str]
