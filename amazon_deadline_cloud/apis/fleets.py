from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_fleet_error import CreateFleetErrorBody, create_fleet_error_mapper
from ..errors.delete_fleet_error import DeleteFleetErrorBody, delete_fleet_error_mapper
from ..errors.get_fleet_error import GetFleetErrorBody, get_fleet_error_mapper
from ..errors.list_fleets_error import ListFleetsErrorBody, list_fleets_error_mapper
from ..errors.update_fleet_error import UpdateFleetErrorBody, update_fleet_error_mapper
from ..models.create_fleet_response import CreateFleetResponse
from ..models.enums.status_list_fleets import StatusListFleetsOrStr
from ..models.farms_fleets20231012_request import FarmsFleets20231012Request, FarmsFleets20231012RequestDict
from ..models.farms_fleets20231012_request_update_fleet import (
    FarmsFleets20231012RequestUpdateFleet,
    FarmsFleets20231012RequestUpdateFleetDict,
)
from ..models.get_fleet_response import GetFleetResponse
from ..models.list_fleets_response import ListFleetsResponse
from ..server.server import Server


class Fleets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FleetsWithRawResponse(client, server, auth)

    def create_fleet(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFleetResponse:
        """Creates a fleet. Fleets gather information relating to compute, or capacity, for renders within your farms.
        You can choose to manage your own capacity or opt to have fleets fully managed by Deadline Cloud.

        Args:
            farm_id: The farm ID of the farm to connect to the fleet.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_fleet(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a fleet.

        Args:
            farm_id: The farm ID of the farm to remove from the fleet.
            fleet_id: The fleet ID of the fleet to delete.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerErrorException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerErrorException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_fleet(
                farm_id, fleet_id, x_amz_client_token=x_amz_client_token, request_options=request_options
            ),
        )

    def get_fleet(
        self, farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFleetResponse:
        """Get a fleet.

        Args:
            farm_id: The farm ID of the farm in the fleet.
            fleet_id: The fleet ID of the fleet to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_fleet(farm_id, fleet_id, request_options=request_options))

    def list_fleets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        display_name: str | None = None,
        status: StatusListFleetsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFleetsResponse:
        """Lists fleets.

        Args:
            farm_id: The farm ID of the fleets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members to include in the fleet.
            display_name: The display names of a list of fleets. This field can store any content. Escape or encode this
                content before displaying it on a webpage or any other system that might interpret the content of this
                field.
            status: The status of the fleet.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_fleets(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                display_name=display_name,
                status=status,
                request_options=request_options,
            ),
        )

    def update_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a fleet. Workers that are running when you call UpdateFleet keep the instance type and capabilities
        that they launched with until they scale in. Deadline Cloud can schedule jobs that you submit after the update
        on these existing workers, so the new configuration might not take effect immediately. To make sure that all
        workers use the new configuration, set maxWorkerCount to 0, use the ListWorkers operation to confirm that the
        fleet has no workers, and then restore maxWorkerCount.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_fleet(
                farm_id, fleet_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FleetsWithRawResponse:
        return self._with_raw_response


class AsyncFleets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFleetsWithRawResponse(client, server, auth)

    async def create_fleet(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFleetResponse:
        """Creates a fleet. Fleets gather information relating to compute, or capacity, for renders within your farms.
        You can choose to manage your own capacity or opt to have fleets fully managed by Deadline Cloud.

        Args:
            farm_id: The farm ID of the farm to connect to the fleet.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_fleet(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a fleet.

        Args:
            farm_id: The farm ID of the farm to remove from the fleet.
            fleet_id: The fleet ID of the fleet to delete.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerErrorException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerErrorException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_fleet(
                farm_id, fleet_id, x_amz_client_token=x_amz_client_token, request_options=request_options
            ),
        )

    async def get_fleet(
        self, farm_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFleetResponse:
        """Get a fleet.

        Args:
            farm_id: The farm ID of the farm in the fleet.
            fleet_id: The fleet ID of the fleet to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_fleet(farm_id, fleet_id, request_options=request_options))

    async def list_fleets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        display_name: str | None = None,
        status: StatusListFleetsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFleetsResponse:
        """Lists fleets.

        Args:
            farm_id: The farm ID of the fleets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members to include in the fleet.
            display_name: The display names of a list of fleets. This field can store any content. Escape or encode this
                content before displaying it on a webpage or any other system that might interpret the content of this
                field.
            status: The status of the fleet.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_fleets(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                display_name=display_name,
                status=status,
                request_options=request_options,
            ),
        )

    async def update_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a fleet. Workers that are running when you call UpdateFleet keep the instance type and capabilities
        that they launched with until they scale in. Deadline Cloud can schedule jobs that you submit after the update
        on these existing workers, so the new configuration might not take effect immediately. To make sure that all
        workers use the new configuration, set maxWorkerCount to 0, use the ListWorkers operation to confirm that the
        fleet has no workers, and then restore maxWorkerCount.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_fleet(
                farm_id, fleet_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFleetsWithRawResponse:
        return self._with_raw_response


class FleetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_fleet(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFleetResponse, CreateFleetErrorBody]:
        """Creates a fleet. Fleets gather information relating to compute, or capacity, for renders within your farms.
        You can choose to manage your own capacity or opt to have fleets fully managed by Deadline Cloud.

        Args:
            farm_id: The farm ID of the farm to connect to the fleet.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFleetResponse],
            error_mapper=create_fleet_error_mapper,
            request_options=request_options,
        )

    def delete_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFleetErrorBody]:
        """Deletes a fleet.

        Args:
            farm_id: The farm ID of the farm to remove from the fleet.
            fleet_id: The fleet ID of the fleet to delete.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_fleet_error_mapper,
            request_options=request_options,
        )

    def get_fleet(
        self, farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFleetResponse, GetFleetErrorBody]:
        """Get a fleet.

        Args:
            farm_id: The farm ID of the farm in the fleet.
            fleet_id: The fleet ID of the fleet to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFleetResponse],
            error_mapper=get_fleet_error_mapper,
            request_options=request_options,
        )

    def list_fleets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        display_name: str | None = None,
        status: StatusListFleetsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFleetsResponse, ListFleetsErrorBody]:
        """Lists fleets.

        Args:
            farm_id: The farm ID of the fleets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members to include in the fleet.
            display_name: The display names of a list of fleets. This field can store any content. Escape or encode this
                content before displaying it on a webpage or any other system that might interpret the content of this
                field.
            status: The status of the fleet.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
                param[str | None]("displayName", display_name),
                param[StatusListFleetsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFleetsResponse],
            error_mapper=list_fleets_error_mapper,
            request_options=request_options,
        )

    def update_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFleetErrorBody]:
        """Updates a fleet. Workers that are running when you call UpdateFleet keep the instance type and capabilities
        that they launched with until they scale in. Deadline Cloud can schedule jobs that you submit after the update
        on these existing workers, so the new configuration might not take effect immediately. To make sure that all
        workers use the new configuration, set maxWorkerCount to 0, use the ListWorkers operation to confirm that the
        fleet has no workers, and then restore maxWorkerCount.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_fleet_error_mapper,
            request_options=request_options,
        )


class AsyncFleetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_fleet(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFleetResponse, CreateFleetErrorBody]:
        """Creates a fleet. Fleets gather information relating to compute, or capacity, for renders within your farms.
        You can choose to manage your own capacity or opt to have fleets fully managed by Deadline Cloud.

        Args:
            farm_id: The farm ID of the farm to connect to the fleet.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFleetResponse],
            error_mapper=create_fleet_error_mapper,
            request_options=request_options,
        )

    async def delete_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFleetErrorBody]:
        """Deletes a fleet.

        Args:
            farm_id: The farm ID of the farm to remove from the fleet.
            fleet_id: The fleet ID of the fleet to delete.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_fleet_error_mapper,
            request_options=request_options,
        )

    async def get_fleet(
        self, farm_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFleetResponse, GetFleetErrorBody]:
        """Get a fleet.

        Args:
            farm_id: The farm ID of the farm in the fleet.
            fleet_id: The fleet ID of the fleet to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFleetResponse],
            error_mapper=get_fleet_error_mapper,
            request_options=request_options,
        )

    async def list_fleets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        display_name: str | None = None,
        status: StatusListFleetsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFleetsResponse, ListFleetsErrorBody]:
        """Lists fleets.

        Args:
            farm_id: The farm ID of the fleets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members to include in the fleet.
            display_name: The display names of a list of fleets. This field can store any content. Escape or encode this
                content before displaying it on a webpage or any other system that might interpret the content of this
                field.
            status: The status of the fleet.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
                param[str | None]("displayName", display_name),
                param[StatusListFleetsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFleetsResponse],
            error_mapper=list_fleets_error_mapper,
            request_options=request_options,
        )

    async def update_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFleetErrorBody]:
        """Updates a fleet. Workers that are running when you call UpdateFleet keep the instance type and capabilities
        that they launched with until they scale in. Deadline Cloud can schedule jobs that you submit after the update
        on these existing workers, so the new configuration might not take effect immediately. To make sure that all
        workers use the new configuration, set maxWorkerCount to 0, use the ListWorkers operation to confirm that the
        fleet has no workers, and then restore maxWorkerCount.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_fleet_error_mapper,
            request_options=request_options,
        )
