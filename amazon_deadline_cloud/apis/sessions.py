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
from ..errors.get_session_error import GetSessionErrorBody, get_session_error_mapper
from ..errors.list_sessions_error import ListSessionsErrorBody, list_sessions_error_mapper
from ..errors.list_sessions_for_worker_error import (
    ListSessionsForWorkerErrorBody,
    list_sessions_for_worker_error_mapper,
)
from ..errors.update_session_error import UpdateSessionErrorBody, update_session_error_mapper
from ..models.farms_queues_jobs_job_id_sessions_session_id20231012_request import (
    FarmsQueuesJobsJobIdSessionsSessionId20231012Request,
    FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict,
)
from ..models.get_session_response import GetSessionResponse
from ..models.list_sessions_for_worker_response import ListSessionsForWorkerResponse
from ..models.list_sessions_response import ListSessionsResponse
from ..server.server import Server


class Sessions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SessionsWithRawResponse(client, server, auth)

    def get_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSessionResponse:
        """Gets a session.

        Args:
            farm_id: The farm ID for the session.
            queue_id: The queue ID for the session.
            job_id: The job ID for the session.
            session_id: The session ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_session(farm_id, queue_id, job_id, session_id, request_options=request_options)
        )

    def list_sessions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSessionsResponse:
        """Lists sessions.

        Args:
            farm_id: The farm ID for the list of sessions.
            queue_id: The queue ID for the list of sessions
            job_id: The job ID for the list of sessions.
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
            self._with_raw_response.list_sessions(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_sessions_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSessionsForWorkerResponse:
        """Lists sessions for a worker.

        Args:
            farm_id: The farm ID for the session.
            fleet_id: The fleet ID for the session.
            worker_id: The worker ID for the session.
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
            self._with_raw_response.list_sessions_for_worker(
                farm_id,
                fleet_id,
                worker_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdSessionsSessionId20231012Request
            | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a session.

        Args:
            farm_id: The farm ID to update in the session.
            queue_id: The queue ID to update in the session.
            job_id: The job ID to update in the session.
            session_id: The session ID to update.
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
            self._with_raw_response.update_session(
                farm_id,
                queue_id,
                job_id,
                session_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> SessionsWithRawResponse:
        return self._with_raw_response


class AsyncSessions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSessionsWithRawResponse(client, server, auth)

    async def get_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSessionResponse:
        """Gets a session.

        Args:
            farm_id: The farm ID for the session.
            queue_id: The queue ID for the session.
            job_id: The job ID for the session.
            session_id: The session ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_session(
                farm_id, queue_id, job_id, session_id, request_options=request_options
            ),
        )

    async def list_sessions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSessionsResponse:
        """Lists sessions.

        Args:
            farm_id: The farm ID for the list of sessions.
            queue_id: The queue ID for the list of sessions
            job_id: The job ID for the list of sessions.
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
            await self._with_raw_response.list_sessions(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_sessions_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSessionsForWorkerResponse:
        """Lists sessions for a worker.

        Args:
            farm_id: The farm ID for the session.
            fleet_id: The fleet ID for the session.
            worker_id: The worker ID for the session.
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
            await self._with_raw_response.list_sessions_for_worker(
                farm_id,
                fleet_id,
                worker_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdSessionsSessionId20231012Request
            | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a session.

        Args:
            farm_id: The farm ID to update in the session.
            queue_id: The queue ID to update in the session.
            job_id: The job ID to update in the session.
            session_id: The session ID to update.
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
            await self._with_raw_response.update_session(
                farm_id,
                queue_id,
                job_id,
                session_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSessionsWithRawResponse:
        return self._with_raw_response


class SessionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSessionResponse, GetSessionErrorBody]:
        """Gets a session.

        Args:
            farm_id: The farm ID for the session.
            queue_id: The queue ID for the session.
            job_id: The job ID for the session.
            session_id: The session ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions/{sessionId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("sessionId", session_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionResponse],
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    def list_sessions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsResponse, ListSessionsErrorBody]:
        """Lists sessions.

        Args:
            farm_id: The farm ID for the list of sessions.
            queue_id: The queue ID for the list of sessions
            job_id: The job ID for the list of sessions.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSessionsResponse],
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    def list_sessions_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsForWorkerResponse, ListSessionsForWorkerErrorBody]:
        """Lists sessions for a worker.

        Args:
            farm_id: The farm ID for the session.
            fleet_id: The fleet ID for the session.
            worker_id: The worker ID for the session.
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
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/sessions"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSessionsForWorkerResponse],
            error_mapper=list_sessions_for_worker_error_mapper,
            request_options=request_options,
        )

    def update_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdSessionsSessionId20231012Request
            | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSessionErrorBody]:
        """Updates a session.

        Args:
            farm_id: The farm ID to update in the session.
            queue_id: The queue ID to update in the session.
            job_id: The job ID to update in the session.
            session_id: The session ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions/{sessionId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("sessionId", session_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdSessionsSessionId20231012Request
                    | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_session_error_mapper,
            request_options=request_options,
        )


class AsyncSessionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSessionResponse, GetSessionErrorBody]:
        """Gets a session.

        Args:
            farm_id: The farm ID for the session.
            queue_id: The queue ID for the session.
            job_id: The job ID for the session.
            session_id: The session ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions/{sessionId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("sessionId", session_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionResponse],
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    async def list_sessions(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsResponse, ListSessionsErrorBody]:
        """Lists sessions.

        Args:
            farm_id: The farm ID for the list of sessions.
            queue_id: The queue ID for the list of sessions
            job_id: The job ID for the list of sessions.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSessionsResponse],
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_sessions_for_worker(
        self,
        farm_id: str,
        fleet_id: str,
        worker_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsForWorkerResponse, ListSessionsForWorkerErrorBody]:
        """Lists sessions for a worker.

        Args:
            farm_id: The farm ID for the session.
            fleet_id: The fleet ID for the session.
            worker_id: The worker ID for the session.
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
                "/2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/sessions"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("workerId", worker_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSessionsForWorkerResponse],
            error_mapper=list_sessions_for_worker_error_mapper,
            request_options=request_options,
        )

    async def update_session(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        session_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsQueuesJobsJobIdSessionsSessionId20231012Request
            | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSessionErrorBody]:
        """Updates a session.

        Args:
            farm_id: The farm ID to update in the session.
            queue_id: The queue ID to update in the session.
            job_id: The job ID to update in the session.
            session_id: The session ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions/{sessionId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("sessionId", session_id),
            ],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdSessionsSessionId20231012Request
                    | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_session_error_mapper,
            request_options=request_options,
        )
