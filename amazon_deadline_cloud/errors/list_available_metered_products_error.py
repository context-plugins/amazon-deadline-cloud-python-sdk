from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_error_exception import InternalServerErrorException
from ..models.throttling_exception import ThrottlingException

ListAvailableMeteredProductsErrorBody: TypeAlias = ThrottlingException | InternalServerErrorException | RawError


@dataclass(frozen=True, slots=True)
class _ListAvailableMeteredProductsError:
    def map(self, status_code: int, content: bytes) -> ListAvailableMeteredProductsErrorBody:
        match status_code:
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


list_available_metered_products_error_mapper: Final[
    ErrorMapper[ListAvailableMeteredProductsErrorBody]
] = _ListAvailableMeteredProductsError()
