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
from ..errors.create_limit_error import CreateLimitErrorBody, create_limit_error_mapper
from ..errors.delete_limit_error import DeleteLimitErrorBody, delete_limit_error_mapper
from ..errors.get_limit_error import GetLimitErrorBody, get_limit_error_mapper
from ..errors.list_limits_error import ListLimitsErrorBody, list_limits_error_mapper
from ..errors.update_limit_error import UpdateLimitErrorBody, update_limit_error_mapper
from ..models.create_limit_response import CreateLimitResponse
from ..models.farms_limits20231012_request import FarmsLimits20231012Request, FarmsLimits20231012RequestDict
from ..models.farms_limits20231012_request_update_limit import (
    FarmsLimits20231012RequestUpdateLimit,
    FarmsLimits20231012RequestUpdateLimitDict,
)
from ..models.get_limit_response import GetLimitResponse
from ..models.list_limits_response import ListLimitsResponse
from ..server.server import Server


class Limits:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LimitsWithRawResponse(client, server, auth)

    def create_limit(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLimitResponse:
        """Creates a limit that manages the distribution of shared resources, such as floating licenses. A limit can
        throttle work assignments, help manage workloads, and track current usage. Before you use a limit, you must
        associate the limit with one or more queues. You must add the amountRequirementName to a step in a job template
        to declare the limit requirement.

        Args:
            farm_id: The farm ID of the farm that contains the limit.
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
            self._with_raw_response.create_limit(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_limit(
        self, farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes a limit from the specified farm. Before you delete a limit you must use the
        DeleteQueueLimitAssociation operation to remove the association with any queues.

        Args:
            farm_id: The unique identifier of the farm that contains the limit to delete.
            limit_id: The unique identifier of the limit to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_limit(farm_id, limit_id, request_options=request_options))

    def get_limit(
        self, farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLimitResponse:
        """Gets information about a specific limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_limit(farm_id, limit_id, request_options=request_options))

    def list_limits(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLimitsResponse:
        """Gets a list of limits defined in the specified farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of limits to return in each page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_limits(
                farm_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_limit(
        self,
        farm_id: str,
        limit_id: str,
        *,
        body: FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the properties of the specified limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_limit(farm_id, limit_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LimitsWithRawResponse:
        return self._with_raw_response


class AsyncLimits:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLimitsWithRawResponse(client, server, auth)

    async def create_limit(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLimitResponse:
        """Creates a limit that manages the distribution of shared resources, such as floating licenses. A limit can
        throttle work assignments, help manage workloads, and track current usage. Before you use a limit, you must
        associate the limit with one or more queues. You must add the amountRequirementName to a step in a job template
        to declare the limit requirement.

        Args:
            farm_id: The farm ID of the farm that contains the limit.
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
            await self._with_raw_response.create_limit(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_limit(
        self, farm_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes a limit from the specified farm. Before you delete a limit you must use the
        DeleteQueueLimitAssociation operation to remove the association with any queues.

        Args:
            farm_id: The unique identifier of the farm that contains the limit to delete.
            limit_id: The unique identifier of the limit to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.delete_limit(farm_id, limit_id, request_options=request_options))

    async def get_limit(
        self, farm_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLimitResponse:
        """Gets information about a specific limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_limit(farm_id, limit_id, request_options=request_options))

    async def list_limits(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLimitsResponse:
        """Gets a list of limits defined in the specified farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of limits to return in each page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_limits(
                farm_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_limit(
        self,
        farm_id: str,
        limit_id: str,
        *,
        body: FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the properties of the specified limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_limit(farm_id, limit_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLimitsWithRawResponse:
        return self._with_raw_response


class LimitsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_limit(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLimitResponse, CreateLimitErrorBody]:
        """Creates a limit that manages the distribution of shared resources, such as floating licenses. A limit can
        throttle work assignments, help manage workloads, and track current usage. Before you use a limit, you must
        associate the limit with one or more queues. You must add the amountRequirementName to a step in a job template
        to declare the limit requirement.

        Args:
            farm_id: The farm ID of the farm that contains the limit.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLimitResponse],
            error_mapper=create_limit_error_mapper,
            request_options=request_options,
        )

    def delete_limit(
        self, farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLimitErrorBody]:
        """Removes a limit from the specified farm. Before you delete a limit you must use the
        DeleteQueueLimitAssociation operation to remove the association with any queues.

        Args:
            farm_id: The unique identifier of the farm that contains the limit to delete.
            limit_id: The unique identifier of the limit to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits/{limitId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("limitId", limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_limit_error_mapper,
            request_options=request_options,
        )

    def get_limit(
        self, farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLimitResponse, GetLimitErrorBody]:
        """Gets information about a specific limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits/{limitId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("limitId", limit_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLimitResponse],
            error_mapper=get_limit_error_mapper,
            request_options=request_options,
        )

    def list_limits(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLimitsResponse, ListLimitsErrorBody]:
        """Gets a list of limits defined in the specified farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of limits to return in each page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLimitsResponse],
            error_mapper=list_limits_error_mapper,
            request_options=request_options,
        )

    def update_limit(
        self,
        farm_id: str,
        limit_id: str,
        *,
        body: FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLimitErrorBody]:
        """Updates the properties of the specified limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits/{limitId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("limitId", limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_limit_error_mapper,
            request_options=request_options,
        )


class AsyncLimitsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_limit(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLimitResponse, CreateLimitErrorBody]:
        """Creates a limit that manages the distribution of shared resources, such as floating licenses. A limit can
        throttle work assignments, help manage workloads, and track current usage. Before you use a limit, you must
        associate the limit with one or more queues. You must add the amountRequirementName to a step in a job template
        to declare the limit requirement.

        Args:
            farm_id: The farm ID of the farm that contains the limit.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLimitResponse],
            error_mapper=create_limit_error_mapper,
            request_options=request_options,
        )

    async def delete_limit(
        self, farm_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLimitErrorBody]:
        """Removes a limit from the specified farm. Before you delete a limit you must use the
        DeleteQueueLimitAssociation operation to remove the association with any queues.

        Args:
            farm_id: The unique identifier of the farm that contains the limit to delete.
            limit_id: The unique identifier of the limit to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits/{limitId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("limitId", limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_limit_error_mapper,
            request_options=request_options,
        )

    async def get_limit(
        self, farm_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLimitResponse, GetLimitErrorBody]:
        """Gets information about a specific limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits/{limitId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("limitId", limit_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLimitResponse],
            error_mapper=get_limit_error_mapper,
            request_options=request_options,
        )

    async def list_limits(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLimitsResponse, ListLimitsErrorBody]:
        """Gets a list of limits defined in the specified farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of limits to return in each page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLimitsResponse],
            error_mapper=list_limits_error_mapper,
            request_options=request_options,
        )

    async def update_limit(
        self,
        farm_id: str,
        limit_id: str,
        *,
        body: FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLimitErrorBody]:
        """Updates the properties of the specified limit.

        Args:
            farm_id: The unique identifier of the farm that contains the limit.
            limit_id: The unique identifier of the limit to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/limits/{limitId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("limitId", limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_limit_error_mapper,
            request_options=request_options,
        )
