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
from ..errors.get_step_error import GetStepErrorBody, get_step_error_mapper
from ..errors.list_steps_error import ListStepsErrorBody, list_steps_error_mapper
from ..errors.update_step_error import UpdateStepErrorBody, update_step_error_mapper
from ..models.farms_queues_jobs_job_id_steps_step_id20231012_request import (
    FarmsQueuesJobsJobIdStepsStepId20231012Request,
    FarmsQueuesJobsJobIdStepsStepId20231012RequestDict,
)
from ..models.get_step_response import GetStepResponse
from ..models.list_steps_response import ListStepsResponse
from ..server.server import Server


class Steps:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StepsWithRawResponse(client, server, auth)

    def get_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStepResponse:
        """Gets a step.

        Args:
            farm_id: The farm ID for the step.
            queue_id: The queue ID for the step.
            job_id: The job ID for the step.
            step_id: The step ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_step(farm_id, queue_id, job_id, step_id, request_options=request_options)
        )

    def list_steps(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStepsResponse:
        """Lists steps for a job.

        Args:
            farm_id: The farm ID to include on the list of steps.
            queue_id: The queue ID to include on the list of steps.
            job_id: The job ID to include on the list of steps.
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
            self._with_raw_response.list_steps(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepId20231012Request | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a step.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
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
            self._with_raw_response.update_step(
                farm_id,
                queue_id,
                job_id,
                step_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StepsWithRawResponse:
        return self._with_raw_response


class AsyncSteps:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStepsWithRawResponse(client, server, auth)

    async def get_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStepResponse:
        """Gets a step.

        Args:
            farm_id: The farm ID for the step.
            queue_id: The queue ID for the step.
            job_id: The job ID for the step.
            step_id: The step ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_step(farm_id, queue_id, job_id, step_id, request_options=request_options)
        )

    async def list_steps(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStepsResponse:
        """Lists steps for a job.

        Args:
            farm_id: The farm ID to include on the list of steps.
            queue_id: The queue ID to include on the list of steps.
            job_id: The job ID to include on the list of steps.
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
            await self._with_raw_response.list_steps(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepId20231012Request | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a step.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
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
            await self._with_raw_response.update_step(
                farm_id,
                queue_id,
                job_id,
                step_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStepsWithRawResponse:
        return self._with_raw_response


class StepsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStepResponse, GetStepErrorBody]:
        """Gets a step.

        Args:
            farm_id: The farm ID for the step.
            queue_id: The queue ID for the step.
            job_id: The job ID for the step.
            step_id: The step ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStepResponse],
            error_mapper=get_step_error_mapper,
            request_options=request_options,
        )

    def list_steps(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStepsResponse, ListStepsErrorBody]:
        """Lists steps for a job.

        Args:
            farm_id: The farm ID to include on the list of steps.
            queue_id: The queue ID to include on the list of steps.
            job_id: The job ID to include on the list of steps.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStepsResponse],
            error_mapper=list_steps_error_mapper,
            request_options=request_options,
        )

    def update_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepId20231012Request | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStepErrorBody]:
        """Updates a step.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdStepsStepId20231012Request
                    | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_step_error_mapper,
            request_options=request_options,
        )


class AsyncStepsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStepResponse, GetStepErrorBody]:
        """Gets a step.

        Args:
            farm_id: The farm ID for the step.
            queue_id: The queue ID for the step.
            job_id: The job ID for the step.
            step_id: The step ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStepResponse],
            error_mapper=get_step_error_mapper,
            request_options=request_options,
        )

    async def list_steps(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStepsResponse, ListStepsErrorBody]:
        """Lists steps for a job.

        Args:
            farm_id: The farm ID to include on the list of steps.
            queue_id: The queue ID to include on the list of steps.
            job_id: The job ID to include on the list of steps.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStepsResponse],
            error_mapper=list_steps_error_mapper,
            request_options=request_options,
        )

    async def update_step(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdStepsStepId20231012Request | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStepErrorBody]:
        """Updates a step.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            job_id: The job ID to update.
            step_id: The step ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdStepsStepId20231012Request
                    | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_step_error_mapper,
            request_options=request_options,
        )
