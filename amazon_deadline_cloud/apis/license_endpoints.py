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
from ..errors.create_license_endpoint_error import CreateLicenseEndpointErrorBody, create_license_endpoint_error_mapper
from ..errors.delete_license_endpoint_error import DeleteLicenseEndpointErrorBody, delete_license_endpoint_error_mapper
from ..errors.get_license_endpoint_error import GetLicenseEndpointErrorBody, get_license_endpoint_error_mapper
from ..errors.list_license_endpoints_error import ListLicenseEndpointsErrorBody, list_license_endpoints_error_mapper
from ..models.create_license_endpoint_response import CreateLicenseEndpointResponse
from ..models.get_license_endpoint_response import GetLicenseEndpointResponse
from ..models.license_endpoints20231012_request import (
    LicenseEndpoints20231012Request,
    LicenseEndpoints20231012RequestDict,
)
from ..models.list_license_endpoints_response import ListLicenseEndpointsResponse
from ..server.server import Server


class LicenseEndpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseEndpointsWithRawResponse(client, server, auth)

    def create_license_endpoint(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLicenseEndpointResponse:
        """Creates a license endpoint to integrate your various licensed software used for rendering on Deadline Cloud.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerErrorException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_license_endpoint(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_license_endpoint(
        self, license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a license endpoint.

        Args:
            license_endpoint_id: The license endpoint ID of the license endpoint to delete.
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
            self._with_raw_response.delete_license_endpoint(license_endpoint_id, request_options=request_options)
        )

    def get_license_endpoint(
        self, license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLicenseEndpointResponse:
        """Gets a licence endpoint.

        Args:
            license_endpoint_id: The license endpoint ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_license_endpoint(license_endpoint_id, request_options=request_options)
        )

    def list_license_endpoints(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLicenseEndpointsResponse:
        """Lists license endpoints.

        Args:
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
            self._with_raw_response.list_license_endpoints(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LicenseEndpointsWithRawResponse:
        return self._with_raw_response


class AsyncLicenseEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseEndpointsWithRawResponse(client, server, auth)

    async def create_license_endpoint(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLicenseEndpointResponse:
        """Creates a license endpoint to integrate your various licensed software used for rendering on Deadline Cloud.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerErrorException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_license_endpoint(
                x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_license_endpoint(
        self, license_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a license endpoint.

        Args:
            license_endpoint_id: The license endpoint ID of the license endpoint to delete.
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
            await self._with_raw_response.delete_license_endpoint(license_endpoint_id, request_options=request_options)
        )

    async def get_license_endpoint(
        self, license_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLicenseEndpointResponse:
        """Gets a licence endpoint.

        Args:
            license_endpoint_id: The license endpoint ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_license_endpoint(license_endpoint_id, request_options=request_options)
        )

    async def list_license_endpoints(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLicenseEndpointsResponse:
        """Lists license endpoints.

        Args:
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
            await self._with_raw_response.list_license_endpoints(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLicenseEndpointsWithRawResponse:
        return self._with_raw_response


class LicenseEndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_endpoint(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLicenseEndpointResponse, CreateLicenseEndpointErrorBody]:
        """Creates a license endpoint to integrate your various licensed software used for rendering on Deadline Cloud.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/license-endpoints"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLicenseEndpointResponse],
            error_mapper=create_license_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_license_endpoint(
        self, license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLicenseEndpointErrorBody]:
        """Deletes a license endpoint.

        Args:
            license_endpoint_id: The license endpoint ID of the license endpoint to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/license-endpoints/{licenseEndpointId}"),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_license_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_license_endpoint(
        self, license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLicenseEndpointResponse, GetLicenseEndpointErrorBody]:
        """Gets a licence endpoint.

        Args:
            license_endpoint_id: The license endpoint ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/license-endpoints/{licenseEndpointId}"),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLicenseEndpointResponse],
            error_mapper=get_license_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_license_endpoints(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLicenseEndpointsResponse, ListLicenseEndpointsErrorBody]:
        """Lists license endpoints.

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
            url_template=self._server.default("/2023-10-12/license-endpoints"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLicenseEndpointsResponse],
            error_mapper=list_license_endpoints_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_endpoint(
        self,
        *,
        x_amz_client_token: str | None = None,
        body: LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLicenseEndpointResponse, CreateLicenseEndpointErrorBody]:
        """Creates a license endpoint to integrate your various licensed software used for rendering on Deadline Cloud.

        Args:
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/license-endpoints"),
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLicenseEndpointResponse],
            error_mapper=create_license_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_license_endpoint(
        self, license_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLicenseEndpointErrorBody]:
        """Deletes a license endpoint.

        Args:
            license_endpoint_id: The license endpoint ID of the license endpoint to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/license-endpoints/{licenseEndpointId}"),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_license_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_license_endpoint(
        self, license_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLicenseEndpointResponse, GetLicenseEndpointErrorBody]:
        """Gets a licence endpoint.

        Args:
            license_endpoint_id: The license endpoint ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/license-endpoints/{licenseEndpointId}"),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLicenseEndpointResponse],
            error_mapper=get_license_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_license_endpoints(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLicenseEndpointsResponse, ListLicenseEndpointsErrorBody]:
        """Lists license endpoints.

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
            url_template=self._server.default("/2023-10-12/license-endpoints"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLicenseEndpointsResponse],
            error_mapper=list_license_endpoints_error_mapper,
            request_options=request_options,
        )
