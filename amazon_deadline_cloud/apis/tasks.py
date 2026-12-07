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
from ..errors.get_task_error import GetTaskErrorBody, get_task_error_mapper
from ..errors.list_tasks_error import ListTasksErrorBody, list_tasks_error_mapper
from ..errors.update_task_error import UpdateTaskErrorBody, update_task_error_mapper
from ..models.farms_queues_jobs_job_id_steps_step_id_tasks_task_id20231012_request import (
    FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request,
    FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict,
)
from ..models.get_task_response import GetTaskResponse
from ..models.list_tasks_response import ListTasksResponse
from ..server.server import Server


class Tasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TasksWithRawResponse(client, server, auth)

    def get_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTaskResponse:
        """Gets a task.

        Args:
            farm_id: The farm ID of the farm connected to the task.
            queue_id: The queue ID for the queue connected to the task.
            job_id: The job ID of the job connected to the task.
            step_id: The step ID for the step connected to the task.
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_task(
                farm_id, queue_id, job_id, step_id, task_id, request_options=request_options
            ),
        )

    def list_tasks(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTasksResponse:
        """Lists tasks for a job.

        Args:
            farm_id: The farm ID connected to the tasks.
            queue_id: The queue ID connected to the tasks.
            job_id: The job ID for the tasks.
            step_id: The step ID for the tasks.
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
            self._with_raw_response.list_tasks(
                farm_id,
                queue_id,
                job_id,
                step_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request
            | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a task.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
            task_id: The task ID to update.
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
            self._with_raw_response.update_task(
                farm_id,
                queue_id,
                job_id,
                step_id,
                task_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> TasksWithRawResponse:
        return self._with_raw_response


class AsyncTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTasksWithRawResponse(client, server, auth)

    async def get_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTaskResponse:
        """Gets a task.

        Args:
            farm_id: The farm ID of the farm connected to the task.
            queue_id: The queue ID for the queue connected to the task.
            job_id: The job ID of the job connected to the task.
            step_id: The step ID for the step connected to the task.
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_task(
                farm_id, queue_id, job_id, step_id, task_id, request_options=request_options
            ),
        )

    async def list_tasks(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTasksResponse:
        """Lists tasks for a job.

        Args:
            farm_id: The farm ID connected to the tasks.
            queue_id: The queue ID connected to the tasks.
            job_id: The job ID for the tasks.
            step_id: The step ID for the tasks.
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
            await self._with_raw_response.list_tasks(
                farm_id,
                queue_id,
                job_id,
                step_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request
            | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a task.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
            task_id: The task ID to update.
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
            await self._with_raw_response.update_task(
                farm_id,
                queue_id,
                job_id,
                step_id,
                task_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTasksWithRawResponse:
        return self._with_raw_response


class TasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaskResponse, GetTaskErrorBody]:
        """Gets a task.

        Args:
            farm_id: The farm ID of the farm connected to the task.
            queue_id: The queue ID for the queue connected to the task.
            job_id: The job ID of the job connected to the task.
            step_id: The step ID for the step connected to the task.
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/tasks/{taskId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
                param[str]("taskId", task_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTaskResponse],
            error_mapper=get_task_error_mapper,
            request_options=request_options,
        )

    def list_tasks(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTasksResponse, ListTasksErrorBody]:
        """Lists tasks for a job.

        Args:
            farm_id: The farm ID connected to the tasks.
            queue_id: The queue ID connected to the tasks.
            job_id: The job ID for the tasks.
            step_id: The step ID for the tasks.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/tasks"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTasksResponse],
            error_mapper=list_tasks_error_mapper,
            request_options=request_options,
        )

    def update_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request
            | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTaskErrorBody]:
        """Updates a task.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
            task_id: The task ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/tasks/{taskId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
                param[str]("taskId", task_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request
                    | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_task_error_mapper,
            request_options=request_options,
        )


class AsyncTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaskResponse, GetTaskErrorBody]:
        """Gets a task.

        Args:
            farm_id: The farm ID of the farm connected to the task.
            queue_id: The queue ID for the queue connected to the task.
            job_id: The job ID of the job connected to the task.
            step_id: The step ID for the step connected to the task.
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/tasks/{taskId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
                param[str]("taskId", task_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTaskResponse],
            error_mapper=get_task_error_mapper,
            request_options=request_options,
        )

    async def list_tasks(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTasksResponse, ListTasksErrorBody]:
        """Lists tasks for a job.

        Args:
            farm_id: The farm ID connected to the tasks.
            queue_id: The queue ID connected to the tasks.
            job_id: The job ID for the tasks.
            step_id: The step ID for the tasks.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/tasks"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTasksResponse],
            error_mapper=list_tasks_error_mapper,
            request_options=request_options,
        )

    async def update_task(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        task_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request
            | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTaskErrorBody]:
        """Updates a task.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
            task_id: The task ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/tasks/{taskId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
                param[str]("taskId", task_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request
                    | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_task_error_mapper,
            request_options=request_options,
        )
