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
from ..errors.create_monitor_error import CreateMonitorErrorBody, create_monitor_error_mapper
from ..errors.delete_monitor_error import DeleteMonitorErrorBody, delete_monitor_error_mapper
from ..errors.get_monitor_error import GetMonitorErrorBody, get_monitor_error_mapper
from ..errors.list_monitors_error import ListMonitorsErrorBody, list_monitors_error_mapper
from ..errors.update_monitor_error import UpdateMonitorErrorBody, update_monitor_error_mapper
from ..models.create_monitor_response import CreateMonitorResponse
from ..models.get_monitor_response import GetMonitorResponse
from ..models.list_monitors_response import ListMonitorsResponse
from ..models.monitors20231012_request import Monitors20231012Request, Monitors20231012RequestDict
from ..models.monitors20231012_request_update_monitor import (
    Monitors20231012RequestUpdateMonitor,
    Monitors20231012RequestUpdateMonitorDict,
)
from ..server.server import Server


class Monitors:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MonitorsWithRawResponse(client, server, auth)

    def create_monitor(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Monitors20231012Request | Monitors20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMonitorResponse:
        """Creates an Amazon Web Services Deadline Cloud monitor that you can use to view your farms, queues, and
        fleets. After you submit a job, you can track the progress of the tasks and steps that make up the job, and then
        download the job's results.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_monitor(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_monitor(self, monitor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Removes a Deadline Cloud monitor. After you delete a monitor, you can create a new one and attach farms to
        the monitor.

        Args:
            monitor_id: The unique identifier of the monitor to delete. This ID is returned by the CreateMonitor
                operation, and is included in the response to the GetMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_monitor(monitor_id, request_options=request_options))

    def get_monitor(
        self, monitor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMonitorResponse:
        """Gets information about the specified monitor.

        Args:
            monitor_id: The unique identifier for the monitor. This ID is returned by the CreateMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_monitor(monitor_id, request_options=request_options))

    def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMonitorsResponse:
        """Gets a list of your monitors in Deadline Cloud.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_monitors(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_monitor(
        self,
        monitor_id: str,
        *,
        body: Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Modifies the settings for a Deadline Cloud monitor. You can modify one or all of the settings when you call
        UpdateMonitor.

        Args:
            monitor_id: The unique identifier of the monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.update_monitor(monitor_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MonitorsWithRawResponse:
        return self._with_raw_response


class AsyncMonitors:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMonitorsWithRawResponse(client, server, auth)

    async def create_monitor(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Monitors20231012Request | Monitors20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMonitorResponse:
        """Creates an Amazon Web Services Deadline Cloud monitor that you can use to view your farms, queues, and
        fleets. After you submit a job, you can track the progress of the tasks and steps that make up the job, and then
        download the job's results.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_monitor(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_monitor(
        self, monitor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes a Deadline Cloud monitor. After you delete a monitor, you can create a new one and attach farms to
        the monitor.

        Args:
            monitor_id: The unique identifier of the monitor to delete. This ID is returned by the CreateMonitor
                operation, and is included in the response to the GetMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.delete_monitor(monitor_id, request_options=request_options))

    async def get_monitor(
        self, monitor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMonitorResponse:
        """Gets information about the specified monitor.

        Args:
            monitor_id: The unique identifier for the monitor. This ID is returned by the CreateMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_monitor(monitor_id, request_options=request_options))

    async def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMonitorsResponse:
        """Gets a list of your monitors in Deadline Cloud.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_monitors(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_monitor(
        self,
        monitor_id: str,
        *,
        body: Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Modifies the settings for a Deadline Cloud monitor. You can modify one or all of the settings when you call
        UpdateMonitor.

        Args:
            monitor_id: The unique identifier of the monitor to update.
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
            await self._with_raw_response.update_monitor(monitor_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMonitorsWithRawResponse:
        return self._with_raw_response


class MonitorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_monitor(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Monitors20231012Request | Monitors20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMonitorResponse, CreateMonitorErrorBody]:
        """Creates an Amazon Web Services Deadline Cloud monitor that you can use to view your farms, queues, and
        fleets. After you submit a job, you can track the progress of the tasks and steps that make up the job, and then
        download the job's results.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/monitors"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Monitors20231012Request | Monitors20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMonitorResponse],
            error_mapper=create_monitor_error_mapper,
            request_options=request_options,
        )

    def delete_monitor(
        self, monitor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMonitorErrorBody]:
        """Removes a Deadline Cloud monitor. After you delete a monitor, you can create a new one and attach farms to
        the monitor.

        Args:
            monitor_id: The unique identifier of the monitor to delete. This ID is returned by the CreateMonitor
                operation, and is included in the response to the GetMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}"),
            path_params=[param[str]("monitorId", monitor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_monitor_error_mapper,
            request_options=request_options,
        )

    def get_monitor(
        self, monitor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMonitorResponse, GetMonitorErrorBody]:
        """Gets information about the specified monitor.

        Args:
            monitor_id: The unique identifier for the monitor. This ID is returned by the CreateMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}"),
            path_params=[param[str]("monitorId", monitor_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMonitorResponse],
            error_mapper=get_monitor_error_mapper,
            request_options=request_options,
        )

    def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMonitorsResponse, ListMonitorsErrorBody]:
        """Gets a list of your monitors in Deadline Cloud.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/monitors"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMonitorsResponse],
            error_mapper=list_monitors_error_mapper,
            request_options=request_options,
        )

    def update_monitor(
        self,
        monitor_id: str,
        *,
        body: Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMonitorErrorBody]:
        """Modifies the settings for a Deadline Cloud monitor. You can modify one or all of the settings when you call
        UpdateMonitor.

        Args:
            monitor_id: The unique identifier of the monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}"),
            path_params=[param[str]("monitorId", monitor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_monitor_error_mapper,
            request_options=request_options,
        )


class AsyncMonitorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_monitor(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: Monitors20231012Request | Monitors20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMonitorResponse, CreateMonitorErrorBody]:
        """Creates an Amazon Web Services Deadline Cloud monitor that you can use to view your farms, queues, and
        fleets. After you submit a job, you can track the progress of the tasks and steps that make up the job, and then
        download the job's results.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/monitors"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Monitors20231012Request | Monitors20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMonitorResponse],
            error_mapper=create_monitor_error_mapper,
            request_options=request_options,
        )

    async def delete_monitor(
        self, monitor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMonitorErrorBody]:
        """Removes a Deadline Cloud monitor. After you delete a monitor, you can create a new one and attach farms to
        the monitor.

        Args:
            monitor_id: The unique identifier of the monitor to delete. This ID is returned by the CreateMonitor
                operation, and is included in the response to the GetMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}"),
            path_params=[param[str]("monitorId", monitor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_monitor_error_mapper,
            request_options=request_options,
        )

    async def get_monitor(
        self, monitor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMonitorResponse, GetMonitorErrorBody]:
        """Gets information about the specified monitor.

        Args:
            monitor_id: The unique identifier for the monitor. This ID is returned by the CreateMonitor operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}"),
            path_params=[param[str]("monitorId", monitor_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMonitorResponse],
            error_mapper=get_monitor_error_mapper,
            request_options=request_options,
        )

    async def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMonitorsResponse, ListMonitorsErrorBody]:
        """Gets a list of your monitors in Deadline Cloud.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/monitors"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMonitorsResponse],
            error_mapper=list_monitors_error_mapper,
            request_options=request_options,
        )

    async def update_monitor(
        self,
        monitor_id: str,
        *,
        body: Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMonitorErrorBody]:
        """Modifies the settings for a Deadline Cloud monitor. You can modify one or all of the settings when you call
        UpdateMonitor.

        Args:
            monitor_id: The unique identifier of the monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/monitors/{monitorId}"),
            path_params=[param[str]("monitorId", monitor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_monitor_error_mapper,
            request_options=request_options,
        )
