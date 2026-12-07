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
from ..errors.create_queue_error import CreateQueueErrorBody, create_queue_error_mapper
from ..errors.delete_queue_error import DeleteQueueErrorBody, delete_queue_error_mapper
from ..errors.get_queue_error import GetQueueErrorBody, get_queue_error_mapper
from ..errors.list_queues_error import ListQueuesErrorBody, list_queues_error_mapper
from ..errors.update_queue_error import UpdateQueueErrorBody, update_queue_error_mapper
from ..models.create_queue_response import CreateQueueResponse
from ..models.enums.status_list_queues import StatusListQueuesOrStr
from ..models.farms_queues20231012_request import FarmsQueues20231012Request, FarmsQueues20231012RequestDict
from ..models.farms_queues20231012_request_update_queue import (
    FarmsQueues20231012RequestUpdateQueue,
    FarmsQueues20231012RequestUpdateQueueDict,
)
from ..models.get_queue_response import GetQueueResponse
from ..models.list_queues_response import ListQueuesResponse
from ..server.server import Server


class Queues:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueuesWithRawResponse(client, server, auth)

    def create_queue(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateQueueResponse:
        """Creates a queue to coordinate the order in which jobs run on a farm. A queue can also specify where to pull
        resources and indicate where to output completed jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the queue.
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
            self._with_raw_response.create_queue(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_queue(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a queue. You can't recover the jobs in a queue if you delete the queue. Deleting the queue also
        deletes the jobs in that queue.

        Args:
            farm_id: The ID of the farm from which to remove the queue.
            queue_id: The queue ID of the queue to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerErrorException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerErrorException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_queue(farm_id, queue_id, request_options=request_options))

    def get_queue(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetQueueResponse:
        """Gets a queue.

        Args:
            farm_id: The farm ID of the farm in the queue.
            queue_id: The queue ID for the queue to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_queue(farm_id, queue_id, request_options=request_options))

    def list_queues(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        status: StatusListQueuesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueuesResponse:
        """Lists queues.

        Args:
            farm_id: The farm ID of the queue.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal IDs to include in the list of queues.
            status: The status of the queues listed. ACTIVE–The queues are active. SCHEDULING–The queues are scheduling.
                SCHEDULING_BLOCKED–The queue scheduling is blocked for these queues.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_queues(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                status=status,
                request_options=request_options,
            ),
        )

    def update_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a queue.

        Args:
            farm_id: The farm ID to update in the queue.
            queue_id: The queue ID to update.
            x_amz_client_token: The idempotency token to update in the queue.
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
            self._with_raw_response.update_queue(
                farm_id, queue_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> QueuesWithRawResponse:
        return self._with_raw_response


class AsyncQueues:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueuesWithRawResponse(client, server, auth)

    async def create_queue(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateQueueResponse:
        """Creates a queue to coordinate the order in which jobs run on a farm. A queue can also specify where to pull
        resources and indicate where to output completed jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the queue.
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
            await self._with_raw_response.create_queue(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_queue(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a queue. You can't recover the jobs in a queue if you delete the queue. Deleting the queue also
        deletes the jobs in that queue.

        Args:
            farm_id: The ID of the farm from which to remove the queue.
            queue_id: The queue ID of the queue to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerErrorException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerErrorException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_queue(farm_id, queue_id, request_options=request_options))

    async def get_queue(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetQueueResponse:
        """Gets a queue.

        Args:
            farm_id: The farm ID of the farm in the queue.
            queue_id: The queue ID for the queue to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_queue(farm_id, queue_id, request_options=request_options))

    async def list_queues(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        status: StatusListQueuesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueuesResponse:
        """Lists queues.

        Args:
            farm_id: The farm ID of the queue.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal IDs to include in the list of queues.
            status: The status of the queues listed. ACTIVE–The queues are active. SCHEDULING–The queues are scheduling.
                SCHEDULING_BLOCKED–The queue scheduling is blocked for these queues.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_queues(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                status=status,
                request_options=request_options,
            ),
        )

    async def update_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a queue.

        Args:
            farm_id: The farm ID to update in the queue.
            queue_id: The queue ID to update.
            x_amz_client_token: The idempotency token to update in the queue.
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
            await self._with_raw_response.update_queue(
                farm_id, queue_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQueuesWithRawResponse:
        return self._with_raw_response


class QueuesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_queue(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQueueResponse, CreateQueueErrorBody]:
        """Creates a queue to coordinate the order in which jobs run on a farm. A queue can also specify where to pull
        resources and indicate where to output completed jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the queue.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateQueueResponse],
            error_mapper=create_queue_error_mapper,
            request_options=request_options,
        )

    def delete_queue(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteQueueErrorBody]:
        """Deletes a queue. You can't recover the jobs in a queue if you delete the queue. Deleting the queue also
        deletes the jobs in that queue.

        Args:
            farm_id: The ID of the farm from which to remove the queue.
            queue_id: The queue ID of the queue to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_queue_error_mapper,
            request_options=request_options,
        )

    def get_queue(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueueResponse, GetQueueErrorBody]:
        """Gets a queue.

        Args:
            farm_id: The farm ID of the farm in the queue.
            queue_id: The queue ID for the queue to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetQueueResponse],
            error_mapper=get_queue_error_mapper,
            request_options=request_options,
        )

    def list_queues(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        status: StatusListQueuesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueuesResponse, ListQueuesErrorBody]:
        """Lists queues.

        Args:
            farm_id: The farm ID of the queue.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal IDs to include in the list of queues.
            status: The status of the queues listed. ACTIVE–The queues are active. SCHEDULING–The queues are scheduling.
                SCHEDULING_BLOCKED–The queue scheduling is blocked for these queues.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
                param[StatusListQueuesOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueuesResponse],
            error_mapper=list_queues_error_mapper,
            request_options=request_options,
        )

    def update_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueErrorBody]:
        """Updates a queue.

        Args:
            farm_id: The farm ID to update in the queue.
            queue_id: The queue ID to update.
            x_amz_client_token: The idempotency token to update in the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_queue_error_mapper,
            request_options=request_options,
        )


class AsyncQueuesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_queue(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQueueResponse, CreateQueueErrorBody]:
        """Creates a queue to coordinate the order in which jobs run on a farm. A queue can also specify where to pull
        resources and indicate where to output completed jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the queue.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateQueueResponse],
            error_mapper=create_queue_error_mapper,
            request_options=request_options,
        )

    async def delete_queue(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteQueueErrorBody]:
        """Deletes a queue. You can't recover the jobs in a queue if you delete the queue. Deleting the queue also
        deletes the jobs in that queue.

        Args:
            farm_id: The ID of the farm from which to remove the queue.
            queue_id: The queue ID of the queue to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_queue_error_mapper,
            request_options=request_options,
        )

    async def get_queue(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueueResponse, GetQueueErrorBody]:
        """Gets a queue.

        Args:
            farm_id: The farm ID of the farm in the queue.
            queue_id: The queue ID for the queue to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetQueueResponse],
            error_mapper=get_queue_error_mapper,
            request_options=request_options,
        )

    async def list_queues(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        status: StatusListQueuesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueuesResponse, ListQueuesErrorBody]:
        """Lists queues.

        Args:
            farm_id: The farm ID of the queue.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal IDs to include in the list of queues.
            status: The status of the queues listed. ACTIVE–The queues are active. SCHEDULING–The queues are scheduling.
                SCHEDULING_BLOCKED–The queue scheduling is blocked for these queues.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
                param[StatusListQueuesOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueuesResponse],
            error_mapper=list_queues_error_mapper,
            request_options=request_options,
        )

    async def update_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueErrorBody]:
        """Updates a queue.

        Args:
            farm_id: The farm ID to update in the queue.
            queue_id: The queue ID to update.
            x_amz_client_token: The idempotency token to update in the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_queue_error_mapper,
            request_options=request_options,
        )
