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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_volume_error import DeleteVolumeErrorBody, delete_volume_error_mapper
from ..errors.get_volume_error import GetVolumeErrorBody, get_volume_error_mapper
from ..errors.list_volumes_error import ListVolumesErrorBody, list_volumes_error_mapper
from ..models.get_volume_response import GetVolumeResponse
from ..models.list_volumes_response import ListVolumesResponse
from ..server.server import Server


class Volumes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VolumesWithRawResponse(client, server, auth)

    def delete_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to delete.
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
            self._with_raw_response.delete_volume(farm_id, fleet_id, volume_id, request_options=request_options)
        )

    def get_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVolumeResponse:
        """Gets a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_volume(farm_id, fleet_id, volume_id, request_options=request_options))

    def list_volumes(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListVolumesResponse:
        """Lists the persistent volumes in a fleet.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volumes.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_volumes(
                farm_id, fleet_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> VolumesWithRawResponse:
        return self._with_raw_response


class AsyncVolumes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVolumesWithRawResponse(client, server, auth)

    async def delete_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to delete.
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
            await self._with_raw_response.delete_volume(farm_id, fleet_id, volume_id, request_options=request_options)
        )

    async def get_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetVolumeResponse:
        """Gets a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_volume(farm_id, fleet_id, volume_id, request_options=request_options)
        )

    async def list_volumes(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVolumesResponse:
        """Lists the persistent volumes in a fleet.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volumes.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_volumes(
                farm_id, fleet_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVolumesWithRawResponse:
        return self._with_raw_response


class VolumesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteVolumeErrorBody]:
        """Deletes a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/volumes/{volumeId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("volumeId", volume_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_volume_error_mapper,
            request_options=request_options,
        )

    def get_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVolumeResponse, GetVolumeErrorBody]:
        """Gets a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/volumes/{volumeId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("volumeId", volume_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVolumeResponse],
            error_mapper=get_volume_error_mapper,
            request_options=request_options,
        )

    def list_volumes(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVolumesResponse, ListVolumesErrorBody]:
        """Lists the persistent volumes in a fleet.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volumes.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/volumes"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVolumesResponse],
            error_mapper=list_volumes_error_mapper,
            request_options=request_options,
        )


class AsyncVolumesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteVolumeErrorBody]:
        """Deletes a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/volumes/{volumeId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("volumeId", volume_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_volume_error_mapper,
            request_options=request_options,
        )

    async def get_volume(
        self, farm_id: str, fleet_id: str, volume_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetVolumeResponse, GetVolumeErrorBody]:
        """Gets a persistent volume.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volume.
            volume_id: The volume ID of the volume to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/volumes/{volumeId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("volumeId", volume_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVolumeResponse],
            error_mapper=get_volume_error_mapper,
            request_options=request_options,
        )

    async def list_volumes(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVolumesResponse, ListVolumesErrorBody]:
        """Lists the persistent volumes in a fleet.

        Args:
            farm_id: The farm ID of the farm that contains the fleet.
            fleet_id: The fleet ID of the fleet that contains the volumes.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/volumes"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVolumesResponse],
            error_mapper=list_volumes_error_mapper,
            request_options=request_options,
        )
