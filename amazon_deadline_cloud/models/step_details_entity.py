from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepDetailsEntity(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    step_id: str = Field(alias="stepId")
    """The step ID."""

    schema_version: str = Field(alias="schemaVersion")
    """The schema version for a step template."""

    template: dict[str, Any]
    """The template for a step."""

    dependencies: list[str]
    """The dependencies for a step."""

    extensions: Optional[list[str]] = UNSET
    """The Open Job Description extensions that the step uses. This value is used by the worker agent."""

    resolved_symbol_table: Optional[str] = Field(default=UNSET, alias="resolvedSymbolTable")
    """The resolved symbol table for the step's expressions, serialized as JSON. This value is used by the worker
    agent."""


class StepDetailsEntityDict(TypedDict):
    job_id: str
    step_id: str
    schema_version: str
    template: dict[str, Any]
    dependencies: list[str]
    extensions: NotRequired[list[str]]
    resolved_symbol_table: NotRequired[str]
