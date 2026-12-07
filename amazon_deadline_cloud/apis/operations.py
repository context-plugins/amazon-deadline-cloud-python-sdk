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
from ..errors.assume_fleet_role_for_read_error import (
    AssumeFleetRoleForReadErrorBody,
    assume_fleet_role_for_read_error_mapper,
)
from ..errors.assume_fleet_role_for_worker_error import (
    AssumeFleetRoleForWorkerErrorBody,
    assume_fleet_role_for_worker_error_mapper,
)
from ..errors.assume_queue_role_for_read_error import (
    AssumeQueueRoleForReadErrorBody,
    assume_queue_role_for_read_error_mapper,
)
from ..errors.assume_queue_role_for_user_error import (
    AssumeQueueRoleForUserErrorBody,
    assume_queue_role_for_user_error_mapper,
)
from ..errors.assume_queue_role_for_worker_error import (
    AssumeQueueRoleForWorkerErrorBody,
    assume_queue_role_for_worker_error_mapper,
)
from ..errors.batch_get_job_entity_error import BatchGetJobEntityErrorBody, batch_get_job_entity_error_mapper
from ..errors.batch_get_job_error import BatchGetJobErrorBody, batch_get_job_error_mapper
from ..errors.batch_get_session_action_error import (
    BatchGetSessionActionErrorBody,
    batch_get_session_action_error_mapper,
)
from ..errors.batch_get_session_error import BatchGetSessionErrorBody, batch_get_session_error_mapper
from ..errors.batch_get_step_error import BatchGetStepErrorBody, batch_get_step_error_mapper
from ..errors.batch_get_task_error import BatchGetTaskErrorBody, batch_get_task_error_mapper
from ..errors.batch_get_worker_error import BatchGetWorkerErrorBody, batch_get_worker_error_mapper
from ..errors.batch_update_job_error import BatchUpdateJobErrorBody, batch_update_job_error_mapper
from ..errors.batch_update_task_error import BatchUpdateTaskErrorBody, batch_update_task_error_mapper
from ..errors.copy_job_template_error import CopyJobTemplateErrorBody, copy_job_template_error_mapper
from ..errors.get_monitor_settings_error import GetMonitorSettingsErrorBody, get_monitor_settings_error_mapper
from ..errors.get_session_action_error import GetSessionActionErrorBody, get_session_action_error_mapper
from ..errors.get_sessions_statistics_aggregation_error import (
    GetSessionsStatisticsAggregationErrorBody,
    get_sessions_statistics_aggregation_error_mapper,
)
from ..errors.list_job_parameter_definitions_error import (
    ListJobParameterDefinitionsErrorBody,
    list_job_parameter_definitions_error_mapper,
)
from ..errors.list_memberships_error import ListMembershipsErrorBody, list_memberships_error_mapper
from ..errors.list_session_actions_error import ListSessionActionsErrorBody, list_session_actions_error_mapper
from ..errors.list_step_consumers_error import ListStepConsumersErrorBody, list_step_consumers_error_mapper
from ..errors.list_step_dependencies_error import ListStepDependenciesErrorBody, list_step_dependencies_error_mapper
from ..errors.start_sessions_statistics_aggregation_error import (
    StartSessionsStatisticsAggregationErrorBody,
    start_sessions_statistics_aggregation_error_mapper,
)
from ..errors.update_monitor_settings_error import UpdateMonitorSettingsErrorBody, update_monitor_settings_error_mapper
from ..errors.update_worker_schedule_error import UpdateWorkerScheduleErrorBody, update_worker_schedule_error_mapper
from ..models.assume_fleet_role_for_read_response import AssumeFleetRoleForReadResponse
from ..models.assume_fleet_role_for_worker_response import AssumeFleetRoleForWorkerResponse
from ..models.assume_queue_role_for_read_response import AssumeQueueRoleForReadResponse
from ..models.assume_queue_role_for_user_response import AssumeQueueRoleForUserResponse
from ..models.assume_queue_role_for_worker_response import AssumeQueueRoleForWorkerResponse
from ..models.batch_get_job20231012_request import BatchGetJob20231012Request, BatchGetJob20231012RequestDict
from ..models.batch_get_job_entity_response import BatchGetJobEntityResponse
from ..models.batch_get_job_response import BatchGetJobResponse
from ..models.batch_get_session20231012_request import (
    BatchGetSession20231012Request,
    BatchGetSession20231012RequestDict,
)
from ..models.batch_get_session_action20231012_request import (
    BatchGetSessionAction20231012Request,
    BatchGetSessionAction20231012RequestDict,
)
from ..models.batch_get_session_action_response import BatchGetSessionActionResponse
from ..models.batch_get_session_response import BatchGetSessionResponse
from ..models.batch_get_step20231012_request import BatchGetStep20231012Request, BatchGetStep20231012RequestDict
from ..models.batch_get_step_response import BatchGetStepResponse
from ..models.batch_get_task20231012_request import BatchGetTask20231012Request, BatchGetTask20231012RequestDict
from ..models.batch_get_task_response import BatchGetTaskResponse
from ..models.batch_get_worker20231012_request import BatchGetWorker20231012Request, BatchGetWorker20231012RequestDict
from ..models.batch_get_worker_response import BatchGetWorkerResponse
from ..models.batch_update_job20231012_request import BatchUpdateJob20231012Request, BatchUpdateJob20231012RequestDict
from ..models.batch_update_job_response import BatchUpdateJobResponse
from ..models.batch_update_task20231012_request import (
    BatchUpdateTask20231012Request,
    BatchUpdateTask20231012RequestDict,
)
from ..models.batch_update_task_response import BatchUpdateTaskResponse
from ..models.copy_job_template_response import CopyJobTemplateResponse
from ..models.enums.resource_type import ResourceTypeOrStr
from ..models.farms_fleets_workers_worker_id_batch_get_job_entity20231012_request import (
    FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request,
    FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict,
)
from ..models.farms_fleets_workers_worker_id_schedule20231012_request import (
    FarmsFleetsWorkersWorkerIdSchedule20231012Request,
    FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict,
)
from ..models.farms_queues_jobs_job_id_template20231012_request import (
    FarmsQueuesJobsJobIdTemplate20231012Request,
    FarmsQueuesJobsJobIdTemplate20231012RequestDict,
)
from ..models.farms_sessions_statistics_aggregation20231012_request import (
    FarmsSessionsStatisticsAggregation20231012Request,
    FarmsSessionsStatisticsAggregation20231012RequestDict,
)
from ..models.get_monitor_settings_response import GetMonitorSettingsResponse
from ..models.get_session_action_response import GetSessionActionResponse
from ..models.get_sessions_statistics_aggregation_response import GetSessionsStatisticsAggregationResponse
from ..models.list_job_parameter_definitions_response import ListJobParameterDefinitionsResponse
from ..models.list_memberships_response import ListMembershipsResponse
from ..models.list_session_actions_response import ListSessionActionsResponse
from ..models.list_step_consumers_response import ListStepConsumersResponse
from ..models.list_step_dependencies_response import ListStepDependenciesResponse
from ..models.monitors_settings20231012_request import (
    MonitorsSettings20231012Request,
    MonitorsSettings20231012RequestDict,
)
from ..models.start_sessions_statistics_aggregation_response import StartSessionsStatisticsAggregationResponse
from ..models.update_worker_schedule_response import UpdateWorkerScheduleResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def assume_fleet_role_for_read(
        self, farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AssumeFleetRoleForReadResponse:
        """Get Amazon Web Services credentials from the fleet role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.assume_fleet_role_for_read(farm_id, fleet_id, request_options=request_options)
        )

    def assume_fleet_role_for_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AssumeFleetRoleForWorkerResponse:
        """Get credentials from the fleet role for a worker.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID that contains the worker.
            worker_id: The ID of the worker assuming the fleet role.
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
            self._with_raw_response.assume_fleet_role_for_worker(
                farm_id, fleet_id, worker_id, request_options=request_options
            ),
        )

    def assume_queue_role_for_read(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AssumeQueueRoleForReadResponse:
        """Gets Amazon Web Services credentials from the queue role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID of the farm containing the queue.
            queue_id: The queue ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.assume_queue_role_for_read(farm_id, queue_id, request_options=request_options)
        )

    def assume_queue_role_for_user(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AssumeQueueRoleForUserResponse:
        """Allows a user to assume a role for a queue.

        Args:
            farm_id: The farm ID of the queue that the user assumes the role for.
            queue_id: The queue ID of the queue that the user assumes the role for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.assume_queue_role_for_user(farm_id, queue_id, request_options=request_options)
        )

    def assume_queue_role_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        queue_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssumeQueueRoleForWorkerResponse:
        """Allows a worker to assume a queue role.

        Args:
            farm_id: The farm ID of the worker assuming the queue role.
            fleet_id: The fleet ID of the worker assuming the queue role.
            worker_id: The worker ID of the worker assuming the queue role.
            queue_id: The queue ID of the worker assuming the queue role.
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
            self._with_raw_response.assume_queue_role_for_worker(
                farm_id, fleet_id, worker_id, queue_id, request_options=request_options
            ),
        )

    def batch_get_job(
        self,
        *,
        body: BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetJobResponse:
        """Retrieves multiple jobs in a single request. This is a batch version of the GetJob API. The result of getting
        each job is reported individually in the response. Because the batch request can result in a combination of
        successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status
        code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_job(body=body, request_options=request_options))

    def batch_get_job_entity(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request
            | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetJobEntityResponse:
        """Get batched job details for a worker.

        Args:
            farm_id: The farm ID of the worker that's fetching job details. The worker must have an assignment on a job
                to fetch job details.
            fleet_id: The fleet ID of the worker that's fetching job details. The worker must have an assignment on a
                job to fetch job details.
            worker_id: The worker ID of the worker containing the job details to get.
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
            self._with_raw_response.batch_get_job_entity(
                farm_id, fleet_id, worker_id, body=body, request_options=request_options
            ),
        )

    def batch_get_session(
        self,
        *,
        body: BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetSessionResponse:
        """Retrieves multiple sessions in a single request. This is a batch version of the GetSession API. The result of
        getting each session is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_session(body=body, request_options=request_options))

    def batch_get_session_action(
        self,
        *,
        body: BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetSessionActionResponse:
        """Retrieves multiple session actions in a single request. This is a batch version of the GetSessionAction API.
        The result of getting each session action is reported individually in the response. Because the batch request
        can result in a combination of successful and unsuccessful actions, you should check for batch errors even when
        the call returns an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_session_action(body=body, request_options=request_options))

    def batch_get_step(
        self,
        *,
        body: BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetStepResponse:
        """Retrieves multiple steps in a single request. This is a batch version of the GetStep API. The result of
        getting each step is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_step(body=body, request_options=request_options))

    def batch_get_task(
        self,
        *,
        body: BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetTaskResponse:
        """Retrieves multiple tasks in a single request. This is a batch version of the GetTask API. The result of
        getting each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_task(body=body, request_options=request_options))

    def batch_get_worker(
        self,
        *,
        body: BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetWorkerResponse:
        """Retrieves multiple workers in a single request. This is a batch version of the GetWorker API. The result of
        getting each worker is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_worker(body=body, request_options=request_options))

    def batch_update_job(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateJobResponse:
        """Updates multiple jobs in a single request. This is a batch version of the UpdateJob API. The result of
        updating each job is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200. When you change the status of a job to ARCHIVED, the job can't be scheduled or
        archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_job(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def batch_update_task(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateTaskResponse:
        """Updates multiple tasks in a single request. This is a batch version of the UpdateTask API. The result of
        updating each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_task(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def copy_job_template(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CopyJobTemplateResponse:
        """Copies a job template to an Amazon S3 bucket.

        Args:
            farm_id: The farm ID to copy.
            queue_id: The queue ID to copy.
            job_id: The job ID to copy.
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
            self._with_raw_response.copy_job_template(
                farm_id, queue_id, job_id, body=body, request_options=request_options
            ),
        )

    def get_monitor_settings(
        self, monitor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMonitorSettingsResponse:
        """Gets the settings for a Deadline Cloud monitor.

        Args:
            monitor_id: The unique identifier of the monitor. This ID is returned by the CreateMonitor operation, and is
                included in the response to the ListMonitors operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_monitor_settings(monitor_id, request_options=request_options))

    def get_session_action(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_action_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSessionActionResponse:
        """Gets a session action for the job.

        Args:
            farm_id: The farm ID for the session action.
            queue_id: The queue ID for the session action.
            job_id: The job ID for the session.
            session_action_id: The session action ID for the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_session_action(
                farm_id, queue_id, job_id, session_action_id, request_options=request_options
            ),
        )

    def get_sessions_statistics_aggregation(
        self,
        farm_id: str,
        aggregation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSessionsStatisticsAggregationResponse:
        """Gets a set of statistics for queues or farms. Before you can call the GetSessionStatisticsAggregation
        operation, you must first call the StartSessionsStatisticsAggregation operation. Statistics are available for 1
        hour after you call the StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm to include in the statistics. This should be the same as the farm ID
                used in the call to the StartSessionsStatisticsAggregation operation.
            aggregation_id: The identifier returned by the StartSessionsStatisticsAggregation operation that identifies
                the aggregated statistics.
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
            self._with_raw_response.get_sessions_statistics_aggregation(
                farm_id, aggregation_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_job_parameter_definitions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobParameterDefinitionsResponse:
        """Lists parameter definitions of a job.

        Args:
            farm_id: The farm ID of the job to list.
            queue_id: The queue ID to include on the list.
            job_id: The job ID to include on the list.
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
            self._with_raw_response.list_job_parameter_definitions(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_memberships(
        self,
        principal_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        identity_store_id: str | None = None,
        identity_center_region: str | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembershipsResponse:
        """Lists the Deadline Cloud resource memberships associated with a specified IAM Identity Center principal,
        optionally filtered by the requested resource types.

        Args:
            principal_id: The ID of the IAM Identity Center principal whose Deadline Cloud resource memberships you want
                to list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            identity_store_id: The identity store ID that contains the principal. This parameter is required for callers
                that do not use a monitor session.
            identity_center_region: The Region of the IAM Identity Center instance. If not provided, the service
                defaults to the Amazon Web Services Region in which you make the request.
            resource_types: The resource types to include when listing the principal's memberships. If not specified,
                memberships for all supported resource types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_memberships(
                principal_id,
                next_token=next_token,
                max_results=max_results,
                identity_store_id=identity_store_id,
                identity_center_region=identity_center_region,
                resource_types=resource_types,
                request_options=request_options,
            ),
        )

    def list_session_actions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        session_id: str | None = None,
        task_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSessionActionsResponse:
        """Lists session actions.

        Args:
            farm_id: The farm ID for the session actions list.
            queue_id: The queue ID for the session actions list.
            job_id: The job ID for the session actions list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            session_id: The session ID to include on the sessions action list.
            task_id: The task ID for the session actions list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_session_actions(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                session_id=session_id,
                task_id=task_id,
                request_options=request_options,
            ),
        )

    def list_step_consumers(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStepConsumersResponse:
        """Lists step consumers.

        Args:
            farm_id: The farm ID for the list of step consumers.
            queue_id: The queue ID for the step consumer.
            job_id: The job ID for the step consumer.
            step_id: The step ID to include on the list.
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
            self._with_raw_response.list_step_consumers(
                farm_id,
                queue_id,
                job_id,
                step_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_step_dependencies(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStepDependenciesResponse:
        """Lists the dependencies for a step.

        Args:
            farm_id: The farm ID for the step dependencies list.
            queue_id: The queue ID for the step dependencies list.
            job_id: The job ID for the step dependencies list.
            step_id: The step ID to include on the list.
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
            self._with_raw_response.list_step_dependencies(
                farm_id,
                queue_id,
                job_id,
                step_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_sessions_statistics_aggregation(
        self,
        farm_id: str,
        *,
        body: (
            FarmsSessionsStatisticsAggregation20231012Request
            | FarmsSessionsStatisticsAggregation20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartSessionsStatisticsAggregationResponse:
        """Starts an asynchronous request for getting aggregated statistics about queues and farms. Get the statistics
        using the GetSessionsStatisticsAggregation operation. You can only have one running aggregation for your
        Deadline Cloud farm. Call the GetSessionsStatisticsAggregation operation and check the status field to see if an
        aggregation is running. Statistics are available for 1 hour after you call the
        StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm that contains queues or fleets to return statistics for.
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
            self._with_raw_response.start_sessions_statistics_aggregation(
                farm_id, body=body, request_options=request_options
            ),
        )

    def update_monitor_settings(
        self,
        monitor_id: str,
        *,
        body: MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the settings for a Deadline Cloud monitor. Keys present in the request are upserted; keys absent are
        left unchanged. Send an empty string value to delete a key.

        Args:
            monitor_id: The unique identifier of the monitor to update settings for.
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
            self._with_raw_response.update_monitor_settings(monitor_id, body=body, request_options=request_options)
        )

    def update_worker_schedule(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdSchedule20231012Request
            | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateWorkerScheduleResponse:
        """Updates the schedule for a worker.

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
            self._with_raw_response.update_worker_schedule(
                farm_id, fleet_id, worker_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def assume_fleet_role_for_read(
        self, farm_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AssumeFleetRoleForReadResponse:
        """Get Amazon Web Services credentials from the fleet role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.assume_fleet_role_for_read(farm_id, fleet_id, request_options=request_options)
        )

    async def assume_fleet_role_for_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AssumeFleetRoleForWorkerResponse:
        """Get credentials from the fleet role for a worker.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID that contains the worker.
            worker_id: The ID of the worker assuming the fleet role.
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
            await self._with_raw_response.assume_fleet_role_for_worker(
                farm_id, fleet_id, worker_id, request_options=request_options
            ),
        )

    async def assume_queue_role_for_read(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AssumeQueueRoleForReadResponse:
        """Gets Amazon Web Services credentials from the queue role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID of the farm containing the queue.
            queue_id: The queue ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.assume_queue_role_for_read(farm_id, queue_id, request_options=request_options)
        )

    async def assume_queue_role_for_user(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AssumeQueueRoleForUserResponse:
        """Allows a user to assume a role for a queue.

        Args:
            farm_id: The farm ID of the queue that the user assumes the role for.
            queue_id: The queue ID of the queue that the user assumes the role for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.assume_queue_role_for_user(farm_id, queue_id, request_options=request_options)
        )

    async def assume_queue_role_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        queue_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssumeQueueRoleForWorkerResponse:
        """Allows a worker to assume a queue role.

        Args:
            farm_id: The farm ID of the worker assuming the queue role.
            fleet_id: The fleet ID of the worker assuming the queue role.
            worker_id: The worker ID of the worker assuming the queue role.
            queue_id: The queue ID of the worker assuming the queue role.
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
            await self._with_raw_response.assume_queue_role_for_worker(
                farm_id, fleet_id, worker_id, queue_id, request_options=request_options
            ),
        )

    async def batch_get_job(
        self,
        *,
        body: BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetJobResponse:
        """Retrieves multiple jobs in a single request. This is a batch version of the GetJob API. The result of getting
        each job is reported individually in the response. Because the batch request can result in a combination of
        successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status
        code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_job(body=body, request_options=request_options))

    async def batch_get_job_entity(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request
            | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetJobEntityResponse:
        """Get batched job details for a worker.

        Args:
            farm_id: The farm ID of the worker that's fetching job details. The worker must have an assignment on a job
                to fetch job details.
            fleet_id: The fleet ID of the worker that's fetching job details. The worker must have an assignment on a
                job to fetch job details.
            worker_id: The worker ID of the worker containing the job details to get.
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
            await self._with_raw_response.batch_get_job_entity(
                farm_id, fleet_id, worker_id, body=body, request_options=request_options
            ),
        )

    async def batch_get_session(
        self,
        *,
        body: BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetSessionResponse:
        """Retrieves multiple sessions in a single request. This is a batch version of the GetSession API. The result of
        getting each session is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_session(body=body, request_options=request_options))

    async def batch_get_session_action(
        self,
        *,
        body: BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetSessionActionResponse:
        """Retrieves multiple session actions in a single request. This is a batch version of the GetSessionAction API.
        The result of getting each session action is reported individually in the response. Because the batch request
        can result in a combination of successful and unsuccessful actions, you should check for batch errors even when
        the call returns an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_session_action(body=body, request_options=request_options)
        )

    async def batch_get_step(
        self,
        *,
        body: BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetStepResponse:
        """Retrieves multiple steps in a single request. This is a batch version of the GetStep API. The result of
        getting each step is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_step(body=body, request_options=request_options))

    async def batch_get_task(
        self,
        *,
        body: BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetTaskResponse:
        """Retrieves multiple tasks in a single request. This is a batch version of the GetTask API. The result of
        getting each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_task(body=body, request_options=request_options))

    async def batch_get_worker(
        self,
        *,
        body: BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetWorkerResponse:
        """Retrieves multiple workers in a single request. This is a batch version of the GetWorker API. The result of
        getting each worker is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_worker(body=body, request_options=request_options))

    async def batch_update_job(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateJobResponse:
        """Updates multiple jobs in a single request. This is a batch version of the UpdateJob API. The result of
        updating each job is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200. When you change the status of a job to ARCHIVED, the job can't be scheduled or
        archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_job(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def batch_update_task(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateTaskResponse:
        """Updates multiple tasks in a single request. This is a batch version of the UpdateTask API. The result of
        updating each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_task(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def copy_job_template(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CopyJobTemplateResponse:
        """Copies a job template to an Amazon S3 bucket.

        Args:
            farm_id: The farm ID to copy.
            queue_id: The queue ID to copy.
            job_id: The job ID to copy.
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
            await self._with_raw_response.copy_job_template(
                farm_id, queue_id, job_id, body=body, request_options=request_options
            ),
        )

    async def get_monitor_settings(
        self, monitor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMonitorSettingsResponse:
        """Gets the settings for a Deadline Cloud monitor.

        Args:
            monitor_id: The unique identifier of the monitor. This ID is returned by the CreateMonitor operation, and is
                included in the response to the ListMonitors operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_monitor_settings(monitor_id, request_options=request_options))

    async def get_session_action(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_action_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSessionActionResponse:
        """Gets a session action for the job.

        Args:
            farm_id: The farm ID for the session action.
            queue_id: The queue ID for the session action.
            job_id: The job ID for the session.
            session_action_id: The session action ID for the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_session_action(
                farm_id, queue_id, job_id, session_action_id, request_options=request_options
            ),
        )

    async def get_sessions_statistics_aggregation(
        self,
        farm_id: str,
        aggregation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSessionsStatisticsAggregationResponse:
        """Gets a set of statistics for queues or farms. Before you can call the GetSessionStatisticsAggregation
        operation, you must first call the StartSessionsStatisticsAggregation operation. Statistics are available for 1
        hour after you call the StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm to include in the statistics. This should be the same as the farm ID
                used in the call to the StartSessionsStatisticsAggregation operation.
            aggregation_id: The identifier returned by the StartSessionsStatisticsAggregation operation that identifies
                the aggregated statistics.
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
            await self._with_raw_response.get_sessions_statistics_aggregation(
                farm_id, aggregation_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_job_parameter_definitions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobParameterDefinitionsResponse:
        """Lists parameter definitions of a job.

        Args:
            farm_id: The farm ID of the job to list.
            queue_id: The queue ID to include on the list.
            job_id: The job ID to include on the list.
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
            await self._with_raw_response.list_job_parameter_definitions(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_memberships(
        self,
        principal_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        identity_store_id: str | None = None,
        identity_center_region: str | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembershipsResponse:
        """Lists the Deadline Cloud resource memberships associated with a specified IAM Identity Center principal,
        optionally filtered by the requested resource types.

        Args:
            principal_id: The ID of the IAM Identity Center principal whose Deadline Cloud resource memberships you want
                to list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            identity_store_id: The identity store ID that contains the principal. This parameter is required for callers
                that do not use a monitor session.
            identity_center_region: The Region of the IAM Identity Center instance. If not provided, the service
                defaults to the Amazon Web Services Region in which you make the request.
            resource_types: The resource types to include when listing the principal's memberships. If not specified,
                memberships for all supported resource types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_memberships(
                principal_id,
                next_token=next_token,
                max_results=max_results,
                identity_store_id=identity_store_id,
                identity_center_region=identity_center_region,
                resource_types=resource_types,
                request_options=request_options,
            ),
        )

    async def list_session_actions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        session_id: str | None = None,
        task_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSessionActionsResponse:
        """Lists session actions.

        Args:
            farm_id: The farm ID for the session actions list.
            queue_id: The queue ID for the session actions list.
            job_id: The job ID for the session actions list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            session_id: The session ID to include on the sessions action list.
            task_id: The task ID for the session actions list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_session_actions(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                session_id=session_id,
                task_id=task_id,
                request_options=request_options,
            ),
        )

    async def list_step_consumers(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStepConsumersResponse:
        """Lists step consumers.

        Args:
            farm_id: The farm ID for the list of step consumers.
            queue_id: The queue ID for the step consumer.
            job_id: The job ID for the step consumer.
            step_id: The step ID to include on the list.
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
            await self._with_raw_response.list_step_consumers(
                farm_id,
                queue_id,
                job_id,
                step_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_step_dependencies(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStepDependenciesResponse:
        """Lists the dependencies for a step.

        Args:
            farm_id: The farm ID for the step dependencies list.
            queue_id: The queue ID for the step dependencies list.
            job_id: The job ID for the step dependencies list.
            step_id: The step ID to include on the list.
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
            await self._with_raw_response.list_step_dependencies(
                farm_id,
                queue_id,
                job_id,
                step_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_sessions_statistics_aggregation(
        self,
        farm_id: str,
        *,
        body: (
            FarmsSessionsStatisticsAggregation20231012Request
            | FarmsSessionsStatisticsAggregation20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartSessionsStatisticsAggregationResponse:
        """Starts an asynchronous request for getting aggregated statistics about queues and farms. Get the statistics
        using the GetSessionsStatisticsAggregation operation. You can only have one running aggregation for your
        Deadline Cloud farm. Call the GetSessionsStatisticsAggregation operation and check the status field to see if an
        aggregation is running. Statistics are available for 1 hour after you call the
        StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm that contains queues or fleets to return statistics for.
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
            await self._with_raw_response.start_sessions_statistics_aggregation(
                farm_id, body=body, request_options=request_options
            ),
        )

    async def update_monitor_settings(
        self,
        monitor_id: str,
        *,
        body: MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the settings for a Deadline Cloud monitor. Keys present in the request are upserted; keys absent are
        left unchanged. Send an empty string value to delete a key.

        Args:
            monitor_id: The unique identifier of the monitor to update settings for.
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
            await self._with_raw_response.update_monitor_settings(
                monitor_id, body=body, request_options=request_options
            ),
        )

    async def update_worker_schedule(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdSchedule20231012Request
            | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateWorkerScheduleResponse:
        """Updates the schedule for a worker.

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
            await self._with_raw_response.update_worker_schedule(
                farm_id, fleet_id, worker_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def assume_fleet_role_for_read(
        self, farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeFleetRoleForReadResponse, AssumeFleetRoleForReadErrorBody]:
        """Get Amazon Web Services credentials from the fleet role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/read-roles"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssumeFleetRoleForReadResponse],
            error_mapper=assume_fleet_role_for_read_error_mapper,
            request_options=request_options,
        )

    def assume_fleet_role_for_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeFleetRoleForWorkerResponse, AssumeFleetRoleForWorkerErrorBody]:
        """Get credentials from the fleet role for a worker.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID that contains the worker.
            worker_id: The ID of the worker assuming the fleet role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/fleet-roles"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssumeFleetRoleForWorkerResponse],
            error_mapper=assume_fleet_role_for_worker_error_mapper,
            request_options=request_options,
        )

    def assume_queue_role_for_read(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeQueueRoleForReadResponse, AssumeQueueRoleForReadErrorBody]:
        """Gets Amazon Web Services credentials from the queue role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID of the farm containing the queue.
            queue_id: The queue ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/read-roles"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssumeQueueRoleForReadResponse],
            error_mapper=assume_queue_role_for_read_error_mapper,
            request_options=request_options,
        )

    def assume_queue_role_for_user(
        self, farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeQueueRoleForUserResponse, AssumeQueueRoleForUserErrorBody]:
        """Allows a user to assume a role for a queue.

        Args:
            farm_id: The farm ID of the queue that the user assumes the role for.
            queue_id: The queue ID of the queue that the user assumes the role for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/user-roles"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssumeQueueRoleForUserResponse],
            error_mapper=assume_queue_role_for_user_error_mapper,
            request_options=request_options,
        )

    def assume_queue_role_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        queue_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssumeQueueRoleForWorkerResponse, AssumeQueueRoleForWorkerErrorBody]:
        """Allows a worker to assume a queue role.

        Args:
            farm_id: The farm ID of the worker assuming the queue role.
            fleet_id: The fleet ID of the worker assuming the queue role.
            worker_id: The worker ID of the worker assuming the queue role.
            queue_id: The queue ID of the worker assuming the queue role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/queue-roles"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            query_params=[param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssumeQueueRoleForWorkerResponse],
            error_mapper=assume_queue_role_for_worker_error_mapper,
            request_options=request_options,
        )

    def batch_get_job(
        self,
        *,
        body: BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetJobResponse, BatchGetJobErrorBody]:
        """Retrieves multiple jobs in a single request. This is a batch version of the GetJob API. The result of getting
        each job is reported individually in the response. Because the batch request can result in a combination of
        successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status
        code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-job"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetJobResponse],
            error_mapper=batch_get_job_error_mapper,
            request_options=request_options,
        )

    def batch_get_job_entity(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request
            | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetJobEntityResponse, BatchGetJobEntityErrorBody]:
        """Get batched job details for a worker.

        Args:
            farm_id: The farm ID of the worker that's fetching job details. The worker must have an assignment on a job
                to fetch job details.
            fleet_id: The fleet ID of the worker that's fetching job details. The worker must have an assignment on a
                job to fetch job details.
            worker_id: The worker ID of the worker containing the job details to get.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/batchGetJobEntity"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request
                    | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetJobEntityResponse],
            error_mapper=batch_get_job_entity_error_mapper,
            request_options=request_options,
        )

    def batch_get_session(
        self,
        *,
        body: BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSessionResponse, BatchGetSessionErrorBody]:
        """Retrieves multiple sessions in a single request. This is a batch version of the GetSession API. The result of
        getting each session is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-session"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetSessionResponse],
            error_mapper=batch_get_session_error_mapper,
            request_options=request_options,
        )

    def batch_get_session_action(
        self,
        *,
        body: BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSessionActionResponse, BatchGetSessionActionErrorBody]:
        """Retrieves multiple session actions in a single request. This is a batch version of the GetSessionAction API.
        The result of getting each session action is reported individually in the response. Because the batch request
        can result in a combination of successful and unsuccessful actions, you should check for batch errors even when
        the call returns an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-session-action"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetSessionActionResponse],
            error_mapper=batch_get_session_action_error_mapper,
            request_options=request_options,
        )

    def batch_get_step(
        self,
        *,
        body: BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetStepResponse, BatchGetStepErrorBody]:
        """Retrieves multiple steps in a single request. This is a batch version of the GetStep API. The result of
        getting each step is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-step"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetStepResponse],
            error_mapper=batch_get_step_error_mapper,
            request_options=request_options,
        )

    def batch_get_task(
        self,
        *,
        body: BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetTaskResponse, BatchGetTaskErrorBody]:
        """Retrieves multiple tasks in a single request. This is a batch version of the GetTask API. The result of
        getting each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetTaskResponse],
            error_mapper=batch_get_task_error_mapper,
            request_options=request_options,
        )

    def batch_get_worker(
        self,
        *,
        body: BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetWorkerResponse, BatchGetWorkerErrorBody]:
        """Retrieves multiple workers in a single request. This is a batch version of the GetWorker API. The result of
        getting each worker is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-worker"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetWorkerResponse],
            error_mapper=batch_get_worker_error_mapper,
            request_options=request_options,
        )

    def batch_update_job(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateJobResponse, BatchUpdateJobErrorBody]:
        """Updates multiple jobs in a single request. This is a batch version of the UpdateJob API. The result of
        updating each job is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200. When you change the status of a job to ARCHIVED, the job can't be scheduled or
        archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/batch-update-job"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateJobResponse],
            error_mapper=batch_update_job_error_mapper,
            request_options=request_options,
        )

    def batch_update_task(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateTaskResponse, BatchUpdateTaskErrorBody]:
        """Updates multiple tasks in a single request. This is a batch version of the UpdateTask API. The result of
        updating each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/batch-update-task"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateTaskResponse],
            error_mapper=batch_update_task_error_mapper,
            request_options=request_options,
        )

    def copy_job_template(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyJobTemplateResponse, CopyJobTemplateErrorBody]:
        """Copies a job template to an Amazon S3 bucket.

        Args:
            farm_id: The farm ID to copy.
            queue_id: The queue ID to copy.
            job_id: The job ID to copy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/template"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CopyJobTemplateResponse],
            error_mapper=copy_job_template_error_mapper,
            request_options=request_options,
        )

    def get_monitor_settings(
        self, monitor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMonitorSettingsResponse, GetMonitorSettingsErrorBody]:
        """Gets the settings for a Deadline Cloud monitor.

        Args:
            monitor_id: The unique identifier of the monitor. This ID is returned by the CreateMonitor operation, and is
                included in the response to the ListMonitors operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}/settings"),
            path_params=[param[str]("monitorId", monitor_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMonitorSettingsResponse],
            error_mapper=get_monitor_settings_error_mapper,
            request_options=request_options,
        )

    def get_session_action(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_action_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSessionActionResponse, GetSessionActionErrorBody]:
        """Gets a session action for the job.

        Args:
            farm_id: The farm ID for the session action.
            queue_id: The queue ID for the session action.
            job_id: The job ID for the session.
            session_action_id: The session action ID for the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/session-actions/{sessionActionId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("sessionActionId", session_action_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionActionResponse],
            error_mapper=get_session_action_error_mapper,
            request_options=request_options,
        )

    def get_sessions_statistics_aggregation(
        self,
        farm_id: str,
        aggregation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSessionsStatisticsAggregationResponse, GetSessionsStatisticsAggregationErrorBody]:
        """Gets a set of statistics for queues or farms. Before you can call the GetSessionStatisticsAggregation
        operation, you must first call the StartSessionsStatisticsAggregation operation. Statistics are available for 1
        hour after you call the StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm to include in the statistics. This should be the same as the farm ID
                used in the call to the StartSessionsStatisticsAggregation operation.
            aggregation_id: The identifier returned by the StartSessionsStatisticsAggregation operation that identifies
                the aggregated statistics.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/sessions-statistics-aggregation"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str]("aggregationId", aggregation_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionsStatisticsAggregationResponse],
            error_mapper=get_sessions_statistics_aggregation_error_mapper,
            request_options=request_options,
        )

    def list_job_parameter_definitions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobParameterDefinitionsResponse, ListJobParameterDefinitionsErrorBody]:
        """Lists parameter definitions of a job.

        Args:
            farm_id: The farm ID of the job to list.
            queue_id: The queue ID to include on the list.
            job_id: The job ID to include on the list.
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
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/parameter-definitions"
            ),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobParameterDefinitionsResponse],
            error_mapper=list_job_parameter_definitions_error_mapper,
            request_options=request_options,
        )

    def list_memberships(
        self,
        principal_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        identity_store_id: str | None = None,
        identity_center_region: str | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembershipsResponse, ListMembershipsErrorBody]:
        """Lists the Deadline Cloud resource memberships associated with a specified IAM Identity Center principal,
        optionally filtered by the requested resource types.

        Args:
            principal_id: The ID of the IAM Identity Center principal whose Deadline Cloud resource memberships you want
                to list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            identity_store_id: The identity store ID that contains the principal. This parameter is required for callers
                that do not use a monitor session.
            identity_center_region: The Region of the IAM Identity Center instance. If not provided, the service
                defaults to the Amazon Web Services Region in which you make the request.
            resource_types: The resource types to include when listing the principal's memberships. If not specified,
                memberships for all supported resource types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/memberships"),
            query_params=[
                param[str]("principalId", principal_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("identityStoreId", identity_store_id),
                param[str | None]("identityCenterRegion", identity_center_region),
                param[list[ResourceTypeOrStr] | None]("resourceTypes", resource_types),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembershipsResponse],
            error_mapper=list_memberships_error_mapper,
            request_options=request_options,
        )

    def list_session_actions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        session_id: str | None = None,
        task_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionActionsResponse, ListSessionActionsErrorBody]:
        """Lists session actions.

        Args:
            farm_id: The farm ID for the session actions list.
            queue_id: The queue ID for the session actions list.
            job_id: The job ID for the session actions list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            session_id: The session ID to include on the sessions action list.
            task_id: The task ID for the session actions list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/session-actions"
            ),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("sessionId", session_id),
                param[str | None]("taskId", task_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSessionActionsResponse],
            error_mapper=list_session_actions_error_mapper,
            request_options=request_options,
        )

    def list_step_consumers(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStepConsumersResponse, ListStepConsumersErrorBody]:
        """Lists step consumers.

        Args:
            farm_id: The farm ID for the list of step consumers.
            queue_id: The queue ID for the step consumer.
            job_id: The job ID for the step consumer.
            step_id: The step ID to include on the list.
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
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/consumers"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStepConsumersResponse],
            error_mapper=list_step_consumers_error_mapper,
            request_options=request_options,
        )

    def list_step_dependencies(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStepDependenciesResponse, ListStepDependenciesErrorBody]:
        """Lists the dependencies for a step.

        Args:
            farm_id: The farm ID for the step dependencies list.
            queue_id: The queue ID for the step dependencies list.
            job_id: The job ID for the step dependencies list.
            step_id: The step ID to include on the list.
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
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/dependencies"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStepDependenciesResponse],
            error_mapper=list_step_dependencies_error_mapper,
            request_options=request_options,
        )

    def start_sessions_statistics_aggregation(
        self,
        farm_id: str,
        *,
        body: (
            FarmsSessionsStatisticsAggregation20231012Request
            | FarmsSessionsStatisticsAggregation20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSessionsStatisticsAggregationResponse, StartSessionsStatisticsAggregationErrorBody]:
        """Starts an asynchronous request for getting aggregated statistics about queues and farms. Get the statistics
        using the GetSessionsStatisticsAggregation operation. You can only have one running aggregation for your
        Deadline Cloud farm. Call the GetSessionsStatisticsAggregation operation and check the status field to see if an
        aggregation is running. Statistics are available for 1 hour after you call the
        StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm that contains queues or fleets to return statistics for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/sessions-statistics-aggregation"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsSessionsStatisticsAggregation20231012Request
                    | FarmsSessionsStatisticsAggregation20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartSessionsStatisticsAggregationResponse],
            error_mapper=start_sessions_statistics_aggregation_error_mapper,
            request_options=request_options,
        )

    def update_monitor_settings(
        self,
        monitor_id: str,
        *,
        body: MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMonitorSettingsErrorBody]:
        """Updates the settings for a Deadline Cloud monitor. Keys present in the request are upserted; keys absent are
        left unchanged. Send an empty string value to delete a key.

        Args:
            monitor_id: The unique identifier of the monitor to update settings for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}/settings"),
            path_params=[param[str]("monitorId", monitor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_monitor_settings_error_mapper,
            request_options=request_options,
        )

    def update_worker_schedule(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdSchedule20231012Request
            | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkerScheduleResponse, UpdateWorkerScheduleErrorBody]:
        """Updates the schedule for a worker.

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
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/schedule"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsFleetsWorkersWorkerIdSchedule20231012Request
                    | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateWorkerScheduleResponse],
            error_mapper=update_worker_schedule_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def assume_fleet_role_for_read(
        self, farm_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeFleetRoleForReadResponse, AssumeFleetRoleForReadErrorBody]:
        """Get Amazon Web Services credentials from the fleet role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/read-roles"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssumeFleetRoleForReadResponse],
            error_mapper=assume_fleet_role_for_read_error_mapper,
            request_options=request_options,
        )

    async def assume_fleet_role_for_worker(
        self, farm_id: str, fleet_id: str, worker_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeFleetRoleForWorkerResponse, AssumeFleetRoleForWorkerErrorBody]:
        """Get credentials from the fleet role for a worker.

        Args:
            farm_id: The farm ID for the fleet's farm.
            fleet_id: The fleet ID that contains the worker.
            worker_id: The ID of the worker assuming the fleet role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/fleet-roles"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssumeFleetRoleForWorkerResponse],
            error_mapper=assume_fleet_role_for_worker_error_mapper,
            request_options=request_options,
        )

    async def assume_queue_role_for_read(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeQueueRoleForReadResponse, AssumeQueueRoleForReadErrorBody]:
        """Gets Amazon Web Services credentials from the queue role. The IAM permissions of the credentials are scoped
        down to have read-only access.

        Args:
            farm_id: The farm ID of the farm containing the queue.
            queue_id: The queue ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/read-roles"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssumeQueueRoleForReadResponse],
            error_mapper=assume_queue_role_for_read_error_mapper,
            request_options=request_options,
        )

    async def assume_queue_role_for_user(
        self, farm_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AssumeQueueRoleForUserResponse, AssumeQueueRoleForUserErrorBody]:
        """Allows a user to assume a role for a queue.

        Args:
            farm_id: The farm ID of the queue that the user assumes the role for.
            queue_id: The queue ID of the queue that the user assumes the role for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/user-roles"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssumeQueueRoleForUserResponse],
            error_mapper=assume_queue_role_for_user_error_mapper,
            request_options=request_options,
        )

    async def assume_queue_role_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        queue_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssumeQueueRoleForWorkerResponse, AssumeQueueRoleForWorkerErrorBody]:
        """Allows a worker to assume a queue role.

        Args:
            farm_id: The farm ID of the worker assuming the queue role.
            fleet_id: The fleet ID of the worker assuming the queue role.
            worker_id: The worker ID of the worker assuming the queue role.
            queue_id: The queue ID of the worker assuming the queue role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/queue-roles"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            query_params=[param[str]("queueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssumeQueueRoleForWorkerResponse],
            error_mapper=assume_queue_role_for_worker_error_mapper,
            request_options=request_options,
        )

    async def batch_get_job(
        self,
        *,
        body: BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetJobResponse, BatchGetJobErrorBody]:
        """Retrieves multiple jobs in a single request. This is a batch version of the GetJob API. The result of getting
        each job is reported individually in the response. Because the batch request can result in a combination of
        successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status
        code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-job"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetJobResponse],
            error_mapper=batch_get_job_error_mapper,
            request_options=request_options,
        )

    async def batch_get_job_entity(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request
            | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetJobEntityResponse, BatchGetJobEntityErrorBody]:
        """Get batched job details for a worker.

        Args:
            farm_id: The farm ID of the worker that's fetching job details. The worker must have an assignment on a job
                to fetch job details.
            fleet_id: The fleet ID of the worker that's fetching job details. The worker must have an assignment on a
                job to fetch job details.
            worker_id: The worker ID of the worker containing the job details to get.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/batchGetJobEntity"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request
                    | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetJobEntityResponse],
            error_mapper=batch_get_job_entity_error_mapper,
            request_options=request_options,
        )

    async def batch_get_session(
        self,
        *,
        body: BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSessionResponse, BatchGetSessionErrorBody]:
        """Retrieves multiple sessions in a single request. This is a batch version of the GetSession API. The result of
        getting each session is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-session"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetSessionResponse],
            error_mapper=batch_get_session_error_mapper,
            request_options=request_options,
        )

    async def batch_get_session_action(
        self,
        *,
        body: BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSessionActionResponse, BatchGetSessionActionErrorBody]:
        """Retrieves multiple session actions in a single request. This is a batch version of the GetSessionAction API.
        The result of getting each session action is reported individually in the response. Because the batch request
        can result in a combination of successful and unsuccessful actions, you should check for batch errors even when
        the call returns an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-session-action"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetSessionActionResponse],
            error_mapper=batch_get_session_action_error_mapper,
            request_options=request_options,
        )

    async def batch_get_step(
        self,
        *,
        body: BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetStepResponse, BatchGetStepErrorBody]:
        """Retrieves multiple steps in a single request. This is a batch version of the GetStep API. The result of
        getting each step is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-step"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetStepResponse],
            error_mapper=batch_get_step_error_mapper,
            request_options=request_options,
        )

    async def batch_get_task(
        self,
        *,
        body: BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetTaskResponse, BatchGetTaskErrorBody]:
        """Retrieves multiple tasks in a single request. This is a batch version of the GetTask API. The result of
        getting each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetTaskResponse],
            error_mapper=batch_get_task_error_mapper,
            request_options=request_options,
        )

    async def batch_get_worker(
        self,
        *,
        body: BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetWorkerResponse, BatchGetWorkerErrorBody]:
        """Retrieves multiple workers in a single request. This is a batch version of the GetWorker API. The result of
        getting each worker is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/batch-get-worker"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetWorkerResponse],
            error_mapper=batch_get_worker_error_mapper,
            request_options=request_options,
        )

    async def batch_update_job(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateJobResponse, BatchUpdateJobErrorBody]:
        """Updates multiple jobs in a single request. This is a batch version of the UpdateJob API. The result of
        updating each job is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200. When you change the status of a job to ARCHIVED, the job can't be scheduled or
        archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be recovered.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/batch-update-job"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateJobResponse],
            error_mapper=batch_update_job_error_mapper,
            request_options=request_options,
        )

    async def batch_update_task(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateTaskResponse, BatchUpdateTaskErrorBody]:
        """Updates multiple tasks in a single request. This is a batch version of the UpdateTask API. The result of
        updating each task is reported individually in the response. Because the batch request can result in a
        combination of successful and unsuccessful actions, you should check for batch errors even when the call returns
        an HTTP status code of 200.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/batch-update-task"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateTaskResponse],
            error_mapper=batch_update_task_error_mapper,
            request_options=request_options,
        )

    async def copy_job_template(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyJobTemplateResponse, CopyJobTemplateErrorBody]:
        """Copies a job template to an Amazon S3 bucket.

        Args:
            farm_id: The farm ID to copy.
            queue_id: The queue ID to copy.
            job_id: The job ID to copy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/template"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CopyJobTemplateResponse],
            error_mapper=copy_job_template_error_mapper,
            request_options=request_options,
        )

    async def get_monitor_settings(
        self, monitor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMonitorSettingsResponse, GetMonitorSettingsErrorBody]:
        """Gets the settings for a Deadline Cloud monitor.

        Args:
            monitor_id: The unique identifier of the monitor. This ID is returned by the CreateMonitor operation, and is
                included in the response to the ListMonitors operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}/settings"),
            path_params=[param[str]("monitorId", monitor_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMonitorSettingsResponse],
            error_mapper=get_monitor_settings_error_mapper,
            request_options=request_options,
        )

    async def get_session_action(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_action_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSessionActionResponse, GetSessionActionErrorBody]:
        """Gets a session action for the job.

        Args:
            farm_id: The farm ID for the session action.
            queue_id: The queue ID for the session action.
            job_id: The job ID for the session.
            session_action_id: The session action ID for the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/session-actions/{sessionActionId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("sessionActionId", session_action_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionActionResponse],
            error_mapper=get_session_action_error_mapper,
            request_options=request_options,
        )

    async def get_sessions_statistics_aggregation(
        self,
        farm_id: str,
        aggregation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSessionsStatisticsAggregationResponse, GetSessionsStatisticsAggregationErrorBody]:
        """Gets a set of statistics for queues or farms. Before you can call the GetSessionStatisticsAggregation
        operation, you must first call the StartSessionsStatisticsAggregation operation. Statistics are available for 1
        hour after you call the StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm to include in the statistics. This should be the same as the farm ID
                used in the call to the StartSessionsStatisticsAggregation operation.
            aggregation_id: The identifier returned by the StartSessionsStatisticsAggregation operation that identifies
                the aggregated statistics.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/sessions-statistics-aggregation"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str]("aggregationId", aggregation_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionsStatisticsAggregationResponse],
            error_mapper=get_sessions_statistics_aggregation_error_mapper,
            request_options=request_options,
        )

    async def list_job_parameter_definitions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobParameterDefinitionsResponse, ListJobParameterDefinitionsErrorBody]:
        """Lists parameter definitions of a job.

        Args:
            farm_id: The farm ID of the job to list.
            queue_id: The queue ID to include on the list.
            job_id: The job ID to include on the list.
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
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/parameter-definitions"
            ),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobParameterDefinitionsResponse],
            error_mapper=list_job_parameter_definitions_error_mapper,
            request_options=request_options,
        )

    async def list_memberships(
        self,
        principal_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        identity_store_id: str | None = None,
        identity_center_region: str | None = None,
        resource_types: list[ResourceTypeOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembershipsResponse, ListMembershipsErrorBody]:
        """Lists the Deadline Cloud resource memberships associated with a specified IAM Identity Center principal,
        optionally filtered by the requested resource types.

        Args:
            principal_id: The ID of the IAM Identity Center principal whose Deadline Cloud resource memberships you want
                to list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            identity_store_id: The identity store ID that contains the principal. This parameter is required for callers
                that do not use a monitor session.
            identity_center_region: The Region of the IAM Identity Center instance. If not provided, the service
                defaults to the Amazon Web Services Region in which you make the request.
            resource_types: The resource types to include when listing the principal's memberships. If not specified,
                memberships for all supported resource types are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/memberships"),
            query_params=[
                param[str]("principalId", principal_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("identityStoreId", identity_store_id),
                param[str | None]("identityCenterRegion", identity_center_region),
                param[list[ResourceTypeOrStr] | None]("resourceTypes", resource_types),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembershipsResponse],
            error_mapper=list_memberships_error_mapper,
            request_options=request_options,
        )

    async def list_session_actions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        session_id: str | None = None,
        task_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionActionsResponse, ListSessionActionsErrorBody]:
        """Lists session actions.

        Args:
            farm_id: The farm ID for the session actions list.
            queue_id: The queue ID for the session actions list.
            job_id: The job ID for the session actions list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            session_id: The session ID to include on the sessions action list.
            task_id: The task ID for the session actions list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/session-actions"
            ),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("sessionId", session_id),
                param[str | None]("taskId", task_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSessionActionsResponse],
            error_mapper=list_session_actions_error_mapper,
            request_options=request_options,
        )

    async def list_step_consumers(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStepConsumersResponse, ListStepConsumersErrorBody]:
        """Lists step consumers.

        Args:
            farm_id: The farm ID for the list of step consumers.
            queue_id: The queue ID for the step consumer.
            job_id: The job ID for the step consumer.
            step_id: The step ID to include on the list.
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
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/consumers"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStepConsumersResponse],
            error_mapper=list_step_consumers_error_mapper,
            request_options=request_options,
        )

    async def list_step_dependencies(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        step_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStepDependenciesResponse, ListStepDependenciesErrorBody]:
        """Lists the dependencies for a step.

        Args:
            farm_id: The farm ID for the step dependencies list.
            queue_id: The queue ID for the step dependencies list.
            job_id: The job ID for the step dependencies list.
            step_id: The step ID to include on the list.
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
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/dependencies"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("stepId", step_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStepDependenciesResponse],
            error_mapper=list_step_dependencies_error_mapper,
            request_options=request_options,
        )

    async def start_sessions_statistics_aggregation(
        self,
        farm_id: str,
        *,
        body: (
            FarmsSessionsStatisticsAggregation20231012Request
            | FarmsSessionsStatisticsAggregation20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSessionsStatisticsAggregationResponse, StartSessionsStatisticsAggregationErrorBody]:
        """Starts an asynchronous request for getting aggregated statistics about queues and farms. Get the statistics
        using the GetSessionsStatisticsAggregation operation. You can only have one running aggregation for your
        Deadline Cloud farm. Call the GetSessionsStatisticsAggregation operation and check the status field to see if an
        aggregation is running. Statistics are available for 1 hour after you call the
        StartSessionsStatisticsAggregation operation.

        Args:
            farm_id: The identifier of the farm that contains queues or fleets to return statistics for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/sessions-statistics-aggregation"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsSessionsStatisticsAggregation20231012Request
                    | FarmsSessionsStatisticsAggregation20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartSessionsStatisticsAggregationResponse],
            error_mapper=start_sessions_statistics_aggregation_error_mapper,
            request_options=request_options,
        )

    async def update_monitor_settings(
        self,
        monitor_id: str,
        *,
        body: MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMonitorSettingsErrorBody]:
        """Updates the settings for a Deadline Cloud monitor. Keys present in the request are upserted; keys absent are
        left unchanged. Send an empty string value to delete a key.

        Args:
            monitor_id: The unique identifier of the monitor to update settings for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}/settings"),
            path_params=[param[str]("monitorId", monitor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_monitor_settings_error_mapper,
            request_options=request_options,
        )

    async def update_worker_schedule(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        body: (
            FarmsFleetsWorkersWorkerIdSchedule20231012Request
            | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateWorkerScheduleResponse, UpdateWorkerScheduleErrorBody]:
        """Updates the schedule for a worker.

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
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/schedule"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsFleetsWorkersWorkerIdSchedule20231012Request
                    | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateWorkerScheduleResponse],
            error_mapper=update_worker_schedule_error_mapper,
            request_options=request_options,
        )
