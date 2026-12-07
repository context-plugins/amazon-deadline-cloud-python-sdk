from __future__ import annotations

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
from ..errors.search_jobs_error import SearchJobsErrorBody, search_jobs_error_mapper
from ..errors.search_steps_error import SearchStepsErrorBody, search_steps_error_mapper
from ..errors.search_tasks_error import SearchTasksErrorBody, search_tasks_error_mapper
from ..errors.search_workers_error import SearchWorkersErrorBody, search_workers_error_mapper
from ..models.farms_search_jobs20231012_request import (
    FarmsSearchJobs20231012Request,
    FarmsSearchJobs20231012RequestDict,
)
from ..models.farms_search_steps20231012_request import (
    FarmsSearchSteps20231012Request,
    FarmsSearchSteps20231012RequestDict,
)
from ..models.farms_search_tasks20231012_request import (
    FarmsSearchTasks20231012Request,
    FarmsSearchTasks20231012RequestDict,
)
from ..models.farms_search_workers20231012_request import (
    FarmsSearchWorkers20231012Request,
    FarmsSearchWorkers20231012RequestDict,
)
from ..models.search_jobs_response import SearchJobsResponse
from ..models.search_steps_response import SearchStepsResponse
from ..models.search_tasks_response import SearchTasksResponse
from ..models.search_workers_response import SearchWorkersResponse
from ..server.server import Server


class Search:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SearchWithRawResponse(client, server, auth)

    def search_jobs(
        self,
        farm_id: str,
        *,
        body: FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchJobsResponse:
        """Searches for jobs.

        Args:
            farm_id: The farm ID of the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.search_jobs(farm_id, body=body, request_options=request_options))

    def search_steps(
        self,
        farm_id: str,
        *,
        body: FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchStepsResponse:
        """Searches for steps.

        Args:
            farm_id: The farm ID to use for the step search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.search_steps(farm_id, body=body, request_options=request_options))

    def search_tasks(
        self,
        farm_id: str,
        *,
        body: FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchTasksResponse:
        """Searches for tasks.

        Args:
            farm_id: The farm ID of the task.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.search_tasks(farm_id, body=body, request_options=request_options))

    def search_workers(
        self,
        farm_id: str,
        *,
        body: FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchWorkersResponse:
        """Searches for workers.

        Args:
            farm_id: The farm ID in the workers search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.search_workers(farm_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SearchWithRawResponse:
        return self._with_raw_response


class AsyncSearch:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSearchWithRawResponse(client, server, auth)

    async def search_jobs(
        self,
        farm_id: str,
        *,
        body: FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchJobsResponse:
        """Searches for jobs.

        Args:
            farm_id: The farm ID of the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.search_jobs(farm_id, body=body, request_options=request_options))

    async def search_steps(
        self,
        farm_id: str,
        *,
        body: FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchStepsResponse:
        """Searches for steps.

        Args:
            farm_id: The farm ID to use for the step search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.search_steps(farm_id, body=body, request_options=request_options))

    async def search_tasks(
        self,
        farm_id: str,
        *,
        body: FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchTasksResponse:
        """Searches for tasks.

        Args:
            farm_id: The farm ID of the task.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.search_tasks(farm_id, body=body, request_options=request_options))

    async def search_workers(
        self,
        farm_id: str,
        *,
        body: FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchWorkersResponse:
        """Searches for workers.

        Args:
            farm_id: The farm ID in the workers search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.search_workers(farm_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSearchWithRawResponse:
        return self._with_raw_response


class SearchWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def search_jobs(
        self,
        farm_id: str,
        *,
        body: FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchJobsResponse, SearchJobsErrorBody]:
        """Searches for jobs.

        Args:
            farm_id: The farm ID of the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/jobs"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchJobsResponse],
            error_mapper=search_jobs_error_mapper,
            request_options=request_options,
        )

    def search_steps(
        self,
        farm_id: str,
        *,
        body: FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchStepsResponse, SearchStepsErrorBody]:
        """Searches for steps.

        Args:
            farm_id: The farm ID to use for the step search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/steps"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchStepsResponse],
            error_mapper=search_steps_error_mapper,
            request_options=request_options,
        )

    def search_tasks(
        self,
        farm_id: str,
        *,
        body: FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchTasksResponse, SearchTasksErrorBody]:
        """Searches for tasks.

        Args:
            farm_id: The farm ID of the task.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/tasks"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchTasksResponse],
            error_mapper=search_tasks_error_mapper,
            request_options=request_options,
        )

    def search_workers(
        self,
        farm_id: str,
        *,
        body: FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchWorkersResponse, SearchWorkersErrorBody]:
        """Searches for workers.

        Args:
            farm_id: The farm ID in the workers search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/workers"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchWorkersResponse],
            error_mapper=search_workers_error_mapper,
            request_options=request_options,
        )


class AsyncSearchWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def search_jobs(
        self,
        farm_id: str,
        *,
        body: FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchJobsResponse, SearchJobsErrorBody]:
        """Searches for jobs.

        Args:
            farm_id: The farm ID of the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/jobs"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchJobsResponse],
            error_mapper=search_jobs_error_mapper,
            request_options=request_options,
        )

    async def search_steps(
        self,
        farm_id: str,
        *,
        body: FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchStepsResponse, SearchStepsErrorBody]:
        """Searches for steps.

        Args:
            farm_id: The farm ID to use for the step search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/steps"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchStepsResponse],
            error_mapper=search_steps_error_mapper,
            request_options=request_options,
        )

    async def search_tasks(
        self,
        farm_id: str,
        *,
        body: FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchTasksResponse, SearchTasksErrorBody]:
        """Searches for tasks.

        Args:
            farm_id: The farm ID of the task.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/tasks"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchTasksResponse],
            error_mapper=search_tasks_error_mapper,
            request_options=request_options,
        )

    async def search_workers(
        self,
        farm_id: str,
        *,
        body: FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchWorkersResponse, SearchWorkersErrorBody]:
        """Searches for workers.

        Args:
            farm_id: The farm ID in the workers search.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/search/workers"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchWorkersResponse],
            error_mapper=search_workers_error_mapper,
            request_options=request_options,
        )
