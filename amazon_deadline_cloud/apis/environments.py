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
from ..errors.create_queue_environment_error import (
    CreateQueueEnvironmentErrorBody,
    create_queue_environment_error_mapper,
)
from ..errors.delete_queue_environment_error import (
    DeleteQueueEnvironmentErrorBody,
    delete_queue_environment_error_mapper,
)
from ..errors.get_queue_environment_error import GetQueueEnvironmentErrorBody, get_queue_environment_error_mapper
from ..errors.list_queue_environments_error import ListQueueEnvironmentsErrorBody, list_queue_environments_error_mapper
from ..errors.update_queue_environment_error import (
    UpdateQueueEnvironmentErrorBody,
    update_queue_environment_error_mapper,
)
from ..models.create_queue_environment_response import CreateQueueEnvironmentResponse
from ..models.farms_queues_environments20231012_request import (
    FarmsQueuesEnvironments20231012Request,
    FarmsQueuesEnvironments20231012RequestDict,
)
from ..models.farms_queues_environments_queue_environment_id20231012_request import (
    FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request,
    FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict,
)
from ..models.get_queue_environment_response import GetQueueEnvironmentResponse
from ..models.list_queue_environments_response import ListQueueEnvironmentsResponse
from ..server.server import Server


class Environments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentsWithRawResponse(client, server, auth)

    def create_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateQueueEnvironmentResponse:
        """Creates an environment for a queue that defines how jobs in the queue run.

        Args:
            farm_id: The farm ID of the farm to connect to the environment.
            queue_id: The queue ID to connect the queue and environment.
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
            self._with_raw_response.create_queue_environment(
                farm_id, queue_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a queue environment.

        Args:
            farm_id: The farm ID of the farm from which to remove the queue environment.
            queue_id: The queue ID of the queue environment to delete.
            queue_environment_id: The queue environment ID of the queue environment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_queue_environment(
                farm_id, queue_id, queue_environment_id, request_options=request_options
            ),
        )

    def get_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetQueueEnvironmentResponse:
        """Gets a queue environment.

        Args:
            farm_id: The farm ID for the queue environment.
            queue_id: The queue ID for the queue environment.
            queue_environment_id: The queue environment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_queue_environment(
                farm_id, queue_id, queue_environment_id, request_options=request_options
            ),
        )

    def list_queue_environments(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueueEnvironmentsResponse:
        """Lists queue environments.

        Args:
            farm_id: The farm ID for the queue environment list.
            queue_id: The queue ID for the queue environment list.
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
            self._with_raw_response.list_queue_environments(
                farm_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request
            | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the queue environment.

        Args:
            farm_id: The farm ID of the queue environment to update.
            queue_id: The queue ID of the queue environment to update.
            queue_environment_id: The queue environment ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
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
            self._with_raw_response.update_queue_environment(
                farm_id,
                queue_id,
                queue_environment_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> EnvironmentsWithRawResponse:
        return self._with_raw_response


class AsyncEnvironments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentsWithRawResponse(client, server, auth)

    async def create_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateQueueEnvironmentResponse:
        """Creates an environment for a queue that defines how jobs in the queue run.

        Args:
            farm_id: The farm ID of the farm to connect to the environment.
            queue_id: The queue ID to connect the queue and environment.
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
            await self._with_raw_response.create_queue_environment(
                farm_id, queue_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a queue environment.

        Args:
            farm_id: The farm ID of the farm from which to remove the queue environment.
            queue_id: The queue ID of the queue environment to delete.
            queue_environment_id: The queue environment ID of the queue environment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_queue_environment(
                farm_id, queue_id, queue_environment_id, request_options=request_options
            ),
        )

    async def get_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetQueueEnvironmentResponse:
        """Gets a queue environment.

        Args:
            farm_id: The farm ID for the queue environment.
            queue_id: The queue ID for the queue environment.
            queue_environment_id: The queue environment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_queue_environment(
                farm_id, queue_id, queue_environment_id, request_options=request_options
            ),
        )

    async def list_queue_environments(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueueEnvironmentsResponse:
        """Lists queue environments.

        Args:
            farm_id: The farm ID for the queue environment list.
            queue_id: The queue ID for the queue environment list.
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
            await self._with_raw_response.list_queue_environments(
                farm_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request
            | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the queue environment.

        Args:
            farm_id: The farm ID of the queue environment to update.
            queue_id: The queue ID of the queue environment to update.
            queue_environment_id: The queue environment ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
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
            await self._with_raw_response.update_queue_environment(
                farm_id,
                queue_id,
                queue_environment_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentsWithRawResponse:
        return self._with_raw_response


class EnvironmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQueueEnvironmentResponse, CreateQueueEnvironmentErrorBody]:
        """Creates an environment for a queue that defines how jobs in the queue run.

        Args:
            farm_id: The farm ID of the farm to connect to the environment.
            queue_id: The queue ID to connect the queue and environment.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/environments"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateQueueEnvironmentResponse],
            error_mapper=create_queue_environment_error_mapper,
            request_options=request_options,
        )

    def delete_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteQueueEnvironmentErrorBody]:
        """Deletes a queue environment.

        Args:
            farm_id: The farm ID of the farm from which to remove the queue environment.
            queue_id: The queue ID of the queue environment to delete.
            queue_environment_id: The queue environment ID of the queue environment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("queueEnvironmentId", queue_environment_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_queue_environment_error_mapper,
            request_options=request_options,
        )

    def get_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetQueueEnvironmentResponse, GetQueueEnvironmentErrorBody]:
        """Gets a queue environment.

        Args:
            farm_id: The farm ID for the queue environment.
            queue_id: The queue ID for the queue environment.
            queue_environment_id: The queue environment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("queueEnvironmentId", queue_environment_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetQueueEnvironmentResponse],
            error_mapper=get_queue_environment_error_mapper,
            request_options=request_options,
        )

    def list_queue_environments(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueEnvironmentsResponse, ListQueueEnvironmentsErrorBody]:
        """Lists queue environments.

        Args:
            farm_id: The farm ID for the queue environment list.
            queue_id: The queue ID for the queue environment list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/environments"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueueEnvironmentsResponse],
            error_mapper=list_queue_environments_error_mapper,
            request_options=request_options,
        )

    def update_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request
            | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueEnvironmentErrorBody]:
        """Updates the queue environment.

        Args:
            farm_id: The farm ID of the queue environment to update.
            queue_id: The queue ID of the queue environment to update.
            queue_environment_id: The queue environment ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("queueEnvironmentId", queue_environment_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request
                    | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_queue_environment_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQueueEnvironmentResponse, CreateQueueEnvironmentErrorBody]:
        """Creates an environment for a queue that defines how jobs in the queue run.

        Args:
            farm_id: The farm ID of the farm to connect to the environment.
            queue_id: The queue ID to connect the queue and environment.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/environments"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateQueueEnvironmentResponse],
            error_mapper=create_queue_environment_error_mapper,
            request_options=request_options,
        )

    async def delete_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteQueueEnvironmentErrorBody]:
        """Deletes a queue environment.

        Args:
            farm_id: The farm ID of the farm from which to remove the queue environment.
            queue_id: The queue ID of the queue environment to delete.
            queue_environment_id: The queue environment ID of the queue environment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("queueEnvironmentId", queue_environment_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_queue_environment_error_mapper,
            request_options=request_options,
        )

    async def get_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetQueueEnvironmentResponse, GetQueueEnvironmentErrorBody]:
        """Gets a queue environment.

        Args:
            farm_id: The farm ID for the queue environment.
            queue_id: The queue ID for the queue environment.
            queue_environment_id: The queue environment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("queueEnvironmentId", queue_environment_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetQueueEnvironmentResponse],
            error_mapper=get_queue_environment_error_mapper,
            request_options=request_options,
        )

    async def list_queue_environments(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueEnvironmentsResponse, ListQueueEnvironmentsErrorBody]:
        """Lists queue environments.

        Args:
            farm_id: The farm ID for the queue environment list.
            queue_id: The queue ID for the queue environment list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/environments"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueueEnvironmentsResponse],
            error_mapper=list_queue_environments_error_mapper,
            request_options=request_options,
        )

    async def update_queue_environment(
        self,
        farm_id: str,
        queue_id: str,
        queue_environment_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request
            | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueEnvironmentErrorBody]:
        """Updates the queue environment.

        Args:
            farm_id: The farm ID of the queue environment to update.
            queue_id: The queue ID of the queue environment to update.
            queue_environment_id: The queue environment ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("queueEnvironmentId", queue_environment_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request
                    | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_queue_environment_error_mapper,
            request_options=request_options,
        )
