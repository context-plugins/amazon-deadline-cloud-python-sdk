from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_error_exception import InternalServerErrorException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception_aws_deadline_cloud_fleets_api import (
    ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi,
)
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

AssociateMemberToFleetErrorBody: TypeAlias = (
    ValidationException
    | ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerErrorException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _AssociateMemberToFleetError:
    def map(self, status_code: int, content: bytes) -> AssociateMemberToFleetErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


associate_member_to_fleet_error_mapper: Final[
    ErrorMapper[AssociateMemberToFleetErrorBody]
] = _AssociateMemberToFleetError()
