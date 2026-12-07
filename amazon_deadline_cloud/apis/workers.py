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
from ..errors.create_worker_error import CreateWorkerErrorBody, create_worker_error_mapper
from ..errors.delete_worker_error import DeleteWorkerErrorBody, delete_worker_error_mapper
from ..errors.get_worker_error import GetWorkerErrorBody, get_worker_error_mapper
from ..errors.list_workers_error import ListWorkersErrorBody, list_workers_error_mapper
from ..errors.update_worker_error import UpdateWorkerErrorBody, update_worker_error_mapper
from ..models.create_worker_response import CreateWorkerResponse
from ..models.farms_fleets_workers20231012_request import (
    FarmsFleetsWorkers20231012Request,
    FarmsFleetsWorkers20231012RequestDict,
)
from ..models.farms_fleets_workers_worker_id20231012_request import (
    FarmsFleetsWorkersWorkerId20231012Request,
    FarmsFleetsWorkersWorkerId20231012RequestDict,
)
from ..models.get_worker_response import GetWorkerResponse
from ..models.list_workers_response import ListWorkersResponse
from ..models.update_worker_response import UpdateWorkerResponse
from ..server.server import Server


class Workers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkersWithRawResponse(client, server, auth)

    def create_worker(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkerResponse:
        """Creates a worker. A worker tells your instance how much processing power (vCPU), and memory (GiB) you’ll need
        to assemble the digital assets held within a particular instance. You can specify certain instance types to use,
        or let the worker know which instances types to exclude. Deadline Cloud limits the number of workers to less
        than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker
        count. If you make multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's
        maximum worker count. For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two
        quick CreateWorker calls might successfully create 2 workers instead of 1, resulting in 11 total workers.

        Args:
            farm_id: The farm ID of the farm to connect to the worker.
            fleet_id: The fleet ID to connect to the worker.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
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
            self._with_raw_response.create_worker(
                farm_id, fleet_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a worker.

        Args:
            farm_id: The farm ID of the worker to delete.
            fleet_id: The fleet ID of the worker to delete.
            worker_id: The worker ID of the worker to delete.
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
            self._with_raw_response.delete_worker(farm_id, fleet_id, worker_id, request_options=request_options)
        )

    def get_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkerResponse:
        """Gets a worker.

        Args:
            farm_id: The farm ID for the worker.
            fleet_id: The fleet ID of the worker.
            worker_id: The worker ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_worker(farm_id, fleet_id, worker_id, request_options=request_options))

    def list_workers(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkersResponse:
        """Lists workers.

        Args:
            farm_id: The farm ID connected to the workers.
            fleet_id: The fleet ID of the workers.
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
            self._with_raw_response.list_workers(
                farm_id, fleet_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateWorkerResponse:
        """Updates a worker.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            worker_id: The worker ID to update.
            body: The request body.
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
            self._with_raw_response.update_worker(
                farm_id, fleet_id, worker_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WorkersWithRawResponse:
        return self._with_raw_response


class AsyncWorkers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkersWithRawResponse(client, server, auth)

    async def create_worker(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkerResponse:
        """Creates a worker. A worker tells your instance how much processing power (vCPU), and memory (GiB) you’ll need
        to assemble the digital assets held within a particular instance. You can specify certain instance types to use,
        or let the worker know which instances types to exclude. Deadline Cloud limits the number of workers to less
        than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker
        count. If you make multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's
        maximum worker count. For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two
        quick CreateWorker calls might successfully create 2 workers instead of 1, resulting in 11 total workers.

        Args:
            farm_id: The farm ID of the farm to connect to the worker.
            fleet_id: The fleet ID to connect to the worker.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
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
            await self._with_raw_response.create_worker(
                farm_id, fleet_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a worker.

        Args:
            farm_id: The farm ID of the worker to delete.
            fleet_id: The fleet ID of the worker to delete.
            worker_id: The worker ID of the worker to delete.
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
            await self._with_raw_response.delete_worker(farm_id, fleet_id, worker_id, request_options=request_options)
        )

    async def get_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkerResponse:
        """Gets a worker.

        Args:
            farm_id: The farm ID for the worker.
            fleet_id: The fleet ID of the worker.
            worker_id: The worker ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_worker(farm_id, fleet_id, worker_id, request_options=request_options)
        )

    async def list_workers(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkersResponse:
        """Lists workers.

        Args:
            farm_id: The farm ID connected to the workers.
            fleet_id: The fleet ID of the workers.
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
            await self._with_raw_response.list_workers(
                farm_id, fleet_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateWorkerResponse:
        """Updates a worker.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            worker_id: The worker ID to update.
            body: The request body.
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
            await self._with_raw_response.update_worker(
                farm_id, fleet_id, worker_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkersWithRawResponse:
        return self._with_raw_response


class WorkersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_worker(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkerResponse, CreateWorkerErrorBody]:
        """Creates a worker. A worker tells your instance how much processing power (vCPU), and memory (GiB) you’ll need
        to assemble the digital assets held within a particular instance. You can specify certain instance types to use,
        or let the worker know which instances types to exclude. Deadline Cloud limits the number of workers to less
        than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker
        count. If you make multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's
        maximum worker count. For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two
        quick CreateWorker calls might successfully create 2 workers instead of 1, resulting in 11 total workers.

        Args:
            farm_id: The farm ID of the farm to connect to the worker.
            fleet_id: The fleet ID to connect to the worker.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkerResponse],
            error_mapper=create_worker_error_mapper,
            request_options=request_options,
        )

    def delete_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkerErrorBody]:
        """Deletes a worker.

        Args:
            farm_id: The farm ID of the worker to delete.
            fleet_id: The fleet ID of the worker to delete.
            worker_id: The worker ID of the worker to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_worker_error_mapper,
            request_options=request_options,
        )

    def get_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkerResponse, GetWorkerErrorBody]:
        """Gets a worker.

        Args:
            farm_id: The farm ID for the worker.
            fleet_id: The fleet ID of the worker.
            worker_id: The worker ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkerResponse],
            error_mapper=get_worker_error_mapper,
            request_options=request_options,
        )

    def list_workers(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkersResponse, ListWorkersErrorBody]:
        """Lists workers.

        Args:
            farm_id: The farm ID connected to the workers.
            fleet_id: The fleet ID of the workers.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkersResponse],
            error_mapper=list_workers_error_mapper,
            request_options=request_options,
        )

    def update_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkerResponse, UpdateWorkerErrorBody]:
        """Updates a worker.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            worker_id: The worker ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateWorkerResponse],
            error_mapper=update_worker_error_mapper,
            request_options=request_options,
        )


class AsyncWorkersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_worker(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkerResponse, CreateWorkerErrorBody]:
        """Creates a worker. A worker tells your instance how much processing power (vCPU), and memory (GiB) you’ll need
        to assemble the digital assets held within a particular instance. You can specify certain instance types to use,
        or let the worker know which instances types to exclude. Deadline Cloud limits the number of workers to less
        than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker
        count. If you make multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's
        maximum worker count. For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two
        quick CreateWorker calls might successfully create 2 workers instead of 1, resulting in 11 total workers.

        Args:
            farm_id: The farm ID of the farm to connect to the worker.
            fleet_id: The fleet ID to connect to the worker.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkerResponse],
            error_mapper=create_worker_error_mapper,
            request_options=request_options,
        )

    async def delete_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkerErrorBody]:
        """Deletes a worker.

        Args:
            farm_id: The farm ID of the worker to delete.
            fleet_id: The fleet ID of the worker to delete.
            worker_id: The worker ID of the worker to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_worker_error_mapper,
            request_options=request_options,
        )

    async def get_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkerResponse, GetWorkerErrorBody]:
        """Gets a worker.

        Args:
            farm_id: The farm ID for the worker.
            fleet_id: The fleet ID of the worker.
            worker_id: The worker ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkerResponse],
            error_mapper=get_worker_error_mapper,
            request_options=request_options,
        )

    async def list_workers(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkersResponse, ListWorkersErrorBody]:
        """Lists workers.

        Args:
            farm_id: The farm ID connected to the workers.
            fleet_id: The fleet ID of the workers.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkersResponse],
            error_mapper=list_workers_error_mapper,
            request_options=request_options,
        )

    async def update_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkerResponse, UpdateWorkerErrorBody]:
        """Updates a worker.

        Args:
            farm_id: The farm ID to update.
            fleet_id: The fleet ID to update.
            worker_id: The worker ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateWorkerResponse],
            error_mapper=update_worker_error_mapper,
            request_options=request_options,
        )
