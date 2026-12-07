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
from ..errors.create_job_error import CreateJobErrorBody, create_job_error_mapper
from ..errors.get_job_error import GetJobErrorBody, get_job_error_mapper
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.update_job_error import UpdateJobErrorBody, update_job_error_mapper
from ..models.create_job_response import CreateJobResponse
from ..models.farms_queues_jobs20231012_request import (
    FarmsQueuesJobs20231012Request,
    FarmsQueuesJobs20231012RequestDict,
)
from ..models.farms_queues_jobs_job_id20231012_request import (
    FarmsQueuesJobsJobId20231012Request,
    FarmsQueuesJobsJobId20231012RequestDict,
)
from ..models.get_job_response import GetJobResponse
from ..models.list_jobs_response import ListJobsResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def create_job(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """Creates a job. A job is a set of instructions that Deadline Cloud uses to schedule and run work on available
        workers. For more information, see Deadline Cloud jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the job.
            queue_id: The ID of the queue that the job is submitted to.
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
            self._with_raw_response.create_job(
                farm_id, queue_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def get_job(
        self, farm_id: str, queue_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetJobResponse:
        """Gets a Deadline Cloud job.

        Args:
            farm_id: The farm ID of the farm in the job.
            queue_id: The queue ID associated with the job.
            job_id: The job ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_job(farm_id, queue_id, job_id, request_options=request_options))

    def list_jobs(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists jobs.

        Args:
            farm_id: The farm ID for the jobs.
            queue_id: The queue ID for the job.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members on the jobs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_jobs(
                farm_id,
                queue_id,
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                request_options=request_options,
            ),
        )

    def update_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a job. When you change the status of the job to ARCHIVED, the job can't be scheduled or archived. An
        archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            farm_id: The farm ID of the job to update.
            queue_id: The queue ID of the job to update.
            job_id: The job ID to update.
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
            self._with_raw_response.update_job(
                farm_id,
                queue_id,
                job_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def create_job(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """Creates a job. A job is a set of instructions that Deadline Cloud uses to schedule and run work on available
        workers. For more information, see Deadline Cloud jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the job.
            queue_id: The ID of the queue that the job is submitted to.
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
            await self._with_raw_response.create_job(
                farm_id, queue_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def get_job(
        self, farm_id: str, queue_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetJobResponse:
        """Gets a Deadline Cloud job.

        Args:
            farm_id: The farm ID of the farm in the job.
            queue_id: The queue ID associated with the job.
            job_id: The job ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_job(farm_id, queue_id, job_id, request_options=request_options))

    async def list_jobs(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists jobs.

        Args:
            farm_id: The farm ID for the jobs.
            queue_id: The queue ID for the job.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members on the jobs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_jobs(
                farm_id,
                queue_id,
                next_token=next_token,
                max_results=max_results,
                principal_id=principal_id,
                request_options=request_options,
            ),
        )

    async def update_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a job. When you change the status of the job to ARCHIVED, the job can't be scheduled or archived. An
        archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            farm_id: The farm ID of the job to update.
            queue_id: The queue ID of the job to update.
            job_id: The job ID to update.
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
            await self._with_raw_response.update_job(
                farm_id,
                queue_id,
                job_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_job(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """Creates a job. A job is a set of instructions that Deadline Cloud uses to schedule and run work on available
        workers. For more information, see Deadline Cloud jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the job.
            queue_id: The ID of the queue that the job is submitted to.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    def get_job(
        self, farm_id: str, queue_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResponse, GetJobErrorBody]:
        """Gets a Deadline Cloud job.

        Args:
            farm_id: The farm ID of the farm in the job.
            queue_id: The queue ID associated with the job.
            job_id: The job ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists jobs.

        Args:
            farm_id: The farm ID for the jobs.
            queue_id: The queue ID for the job.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members on the jobs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def update_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateJobErrorBody]:
        """Updates a job. When you change the status of the job to ARCHIVED, the job can't be scheduled or archived. An
        archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            farm_id: The farm ID of the job to update.
            queue_id: The queue ID of the job to update.
            job_id: The job ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_job_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_job(
        self,
        farm_id: str,
        queue_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """Creates a job. A job is a set of instructions that Deadline Cloud uses to schedule and run work on available
        workers. For more information, see Deadline Cloud jobs.

        Args:
            farm_id: The farm ID of the farm to connect to the job.
            queue_id: The ID of the queue that the job is submitted to.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    async def get_job(
        self, farm_id: str, queue_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResponse, GetJobErrorBody]:
        """Gets a Deadline Cloud job.

        Args:
            farm_id: The farm ID of the farm in the job.
            queue_id: The queue ID associated with the job.
            job_id: The job ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        principal_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists jobs.

        Args:
            farm_id: The farm ID for the jobs.
            queue_id: The queue ID for the job.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            principal_id: The principal ID of the members on the jobs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("principalId", principal_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def update_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateJobErrorBody]:
        """Updates a job. When you change the status of the job to ARCHIVED, the job can't be scheduled or archived. An
        archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            farm_id: The farm ID of the job to update.
            queue_id: The queue ID of the job to update.
            job_id: The job ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_job_error_mapper,
            request_options=request_options,
        )
