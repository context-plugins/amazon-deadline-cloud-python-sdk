from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_error_exception import InternalServerErrorException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

BatchUpdateTaskErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ThrottlingException | InternalServerErrorException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchUpdateTaskError:
    def map(self, status_code: int, content: bytes) -> BatchUpdateTaskErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


batch_update_task_error_mapper: Final[ErrorMapper[BatchUpdateTaskErrorBody]] = _BatchUpdateTaskError()
