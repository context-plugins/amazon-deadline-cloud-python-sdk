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
from ..errors.create_farm_error import CreateFarmErrorBody, create_farm_error_mapper
from ..errors.delete_farm_error import DeleteFarmErrorBody, delete_farm_error_mapper
from ..errors.get_farm_error import GetFarmErrorBody, get_farm_error_mapper
from ..errors.list_farms_error import ListFarmsErrorBody, list_farms_error_mapper
from ..errors.update_farm_error import UpdateFarmErrorBody, update_farm_error_mapper
from ..models.create_farm_response import CreateFarmResponse
from ..models.farms20231012_request import Farms20231012Request, Farms20231012RequestDict
from ..models.farms20231012_request_update_farm import (
    Farms20231012RequestUpdateFarm,
    Farms20231012RequestUpdateFarmDict,
)
from ..models.get_farm_response import GetFarmResponse
from ..models.list_farms_response import ListFarmsResponse
from ..server.server import Server


class Farms:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FarmsWithRawResponse(client, server, auth)

    def create_farm(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Farms20231012Request | Farms20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFarmResponse:
        """Creates a farm to allow space for queues and fleets. Farms are the space where the components of your renders
        gather and are pieced together in the cloud. Farms contain budgets and allow you to enforce permissions.
        Deadline Cloud farms are a useful container for large projects.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_farm(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_farm(self, farm_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a farm.

        Args:
            farm_id: The farm ID of the farm to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_farm(farm_id, request_options=request_options))

    def get_farm(self, farm_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetFarmResponse:
        """Get a farm.

        Args:
            farm_id: The farm ID of the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_farm(farm_id, request_options=request_options))

    def list_farms(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFarmsResponse:
        """Lists farms.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the member to list on the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_farms(
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                request_options=request_options,
            ),
        )

    def update_farm(
        self,
        farm_id: str,
        *,
        body: Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a farm.

        Args:
            farm_id: The farm ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.update_farm(farm_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FarmsWithRawResponse:
        return self._with_raw_response


class AsyncFarms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFarmsWithRawResponse(client, server, auth)

    async def create_farm(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Farms20231012Request | Farms20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFarmResponse:
        """Creates a farm to allow space for queues and fleets. Farms are the space where the components of your renders
        gather and are pieced together in the cloud. Farms contain budgets and allow you to enforce permissions.
        Deadline Cloud farms are a useful container for large projects.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_farm(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_farm(
        self, farm_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a farm.

        Args:
            farm_id: The farm ID of the farm to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.delete_farm(farm_id, request_options=request_options))

    async def get_farm(
        self, farm_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFarmResponse:
        """Get a farm.

        Args:
            farm_id: The farm ID of the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_farm(farm_id, request_options=request_options))

    async def list_farms(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFarmsResponse:
        """Lists farms.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the member to list on the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_farms(
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                request_options=request_options,
            ),
        )

    async def update_farm(
        self,
        farm_id: str,
        *,
        body: Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a farm.

        Args:
            farm_id: The farm ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.update_farm(farm_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFarmsWithRawResponse:
        return self._with_raw_response


class FarmsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_farm(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Farms20231012Request | Farms20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFarmResponse, CreateFarmErrorBody]:
        """Creates a farm to allow space for queues and fleets. Farms are the space where the components of your renders
        gather and are pieced together in the cloud. Farms contain budgets and allow you to enforce permissions.
        Deadline Cloud farms are a useful container for large projects.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Farms20231012Request | Farms20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFarmResponse],
            error_mapper=create_farm_error_mapper,
            request_options=request_options,
        )

    def delete_farm(
        self, farm_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFarmErrorBody]:
        """Deletes a farm.

        Args:
            farm_id: The farm ID of the farm to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_farm_error_mapper,
            request_options=request_options,
        )

    def get_farm(
        self, farm_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFarmResponse, GetFarmErrorBody]:
        """Get a farm.

        Args:
            farm_id: The farm ID of the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}"),
            path_params=[param[str]("farmId", farm_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFarmResponse],
            error_mapper=get_farm_error_mapper,
            request_options=request_options,
        )

    def list_farms(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFarmsResponse, ListFarmsErrorBody]:
        """Lists farms.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the member to list on the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFarmsResponse],
            error_mapper=list_farms_error_mapper,
            request_options=request_options,
        )

    def update_farm(
        self,
        farm_id: str,
        *,
        body: Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFarmErrorBody]:
        """Updates a farm.

        Args:
            farm_id: The farm ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_farm_error_mapper,
            request_options=request_options,
        )


class AsyncFarmsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_farm(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Farms20231012Request | Farms20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFarmResponse, CreateFarmErrorBody]:
        """Creates a farm to allow space for queues and fleets. Farms are the space where the components of your renders
        gather and are pieced together in the cloud. Farms contain budgets and allow you to enforce permissions.
        Deadline Cloud farms are a useful container for large projects.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Farms20231012Request | Farms20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFarmResponse],
            error_mapper=create_farm_error_mapper,
            request_options=request_options,
        )

    async def delete_farm(
        self, farm_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFarmErrorBody]:
        """Deletes a farm.

        Args:
            farm_id: The farm ID of the farm to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_farm_error_mapper,
            request_options=request_options,
        )

    async def get_farm(
        self, farm_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFarmResponse, GetFarmErrorBody]:
        """Get a farm.

        Args:
            farm_id: The farm ID of the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}"),
            path_params=[param[str]("farmId", farm_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFarmResponse],
            error_mapper=get_farm_error_mapper,
            request_options=request_options,
        )

    async def list_farms(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFarmsResponse, ListFarmsErrorBody]:
        """Lists farms.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the member to list on the farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFarmsResponse],
            error_mapper=list_farms_error_mapper,
            request_options=request_options,
        )

    async def update_farm(
        self,
        farm_id: str,
        *,
        body: Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFarmErrorBody]:
        """Updates a farm.

        Args:
            farm_id: The farm ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_farm_error_mapper,
            request_options=request_options,
        )
