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
from ..errors.create_storage_profile_error import CreateStorageProfileErrorBody, create_storage_profile_error_mapper
from ..errors.delete_storage_profile_error import DeleteStorageProfileErrorBody, delete_storage_profile_error_mapper
from ..errors.get_storage_profile_error import GetStorageProfileErrorBody, get_storage_profile_error_mapper
from ..errors.get_storage_profile_for_queue_error import (
    GetStorageProfileForQueueErrorBody,
    get_storage_profile_for_queue_error_mapper,
)
from ..errors.list_storage_profiles_error import ListStorageProfilesErrorBody, list_storage_profiles_error_mapper
from ..errors.list_storage_profiles_for_queue_error import (
    ListStorageProfilesForQueueErrorBody,
    list_storage_profiles_for_queue_error_mapper,
)
from ..errors.update_storage_profile_error import UpdateStorageProfileErrorBody, update_storage_profile_error_mapper
from ..models.create_storage_profile_response import CreateStorageProfileResponse
from ..models.farms_storage_profiles20231012_request import (
    FarmsStorageProfiles20231012Request,
    FarmsStorageProfiles20231012RequestDict,
)
from ..models.farms_storage_profiles20231012_request_update_storage_profile import (
    FarmsStorageProfiles20231012RequestUpdateStorageProfile,
    FarmsStorageProfiles20231012RequestUpdateStorageProfileDict,
)
from ..models.get_storage_profile_for_queue_response import GetStorageProfileForQueueResponse
from ..models.get_storage_profile_response import GetStorageProfileResponse
from ..models.list_storage_profiles_for_queue_response import ListStorageProfilesForQueueResponse
from ..models.list_storage_profiles_response import ListStorageProfilesResponse
from ..server.server import Server


class StorageProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StorageProfilesWithRawResponse(client, server, auth)

    def create_storage_profile(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStorageProfileResponse:
        """Creates a storage profile that specifies the operating system, file type, and file location of resources used
        on a farm.

        Args:
            farm_id: The farm ID of the farm to connect to the storage profile.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_storage_profile(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a storage profile.

        Args:
            farm_id: The farm ID of the farm from which to remove the storage profile.
            storage_profile_id: The storage profile ID of the storage profile to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_storage_profile(farm_id, storage_profile_id, request_options=request_options)
        )

    def get_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStorageProfileResponse:
        """Gets a storage profile.

        Args:
            farm_id: The farm ID for the storage profile.
            storage_profile_id: The storage profile ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_storage_profile(farm_id, storage_profile_id, request_options=request_options)
        )

    def get_storage_profile_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        storage_profile_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStorageProfileForQueueResponse:
        """Gets a storage profile for a queue.

        Args:
            farm_id: The farm ID for the queue in storage profile.
            queue_id: The queue ID the queue in the storage profile.
            storage_profile_id: The storage profile ID for the storage profile in the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_storage_profile_for_queue(
                farm_id, queue_id, storage_profile_id, request_options=request_options
            ),
        )

    def list_storage_profiles(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStorageProfilesResponse:
        """Lists storage profiles.

        Args:
            farm_id: The farm ID of the storage profile.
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
            self._with_raw_response.list_storage_profiles(
                farm_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_storage_profiles_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStorageProfilesForQueueResponse:
        """Lists storage profiles for a queue.

        Args:
            farm_id: The farm ID of the queue's storage profile.
            queue_id: The queue ID for the storage profile.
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
            self._with_raw_response.list_storage_profiles_for_queue(
                farm_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_storage_profile(
        self,
        farm_id: str,
        storage_profile_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsStorageProfiles20231012RequestUpdateStorageProfile
            | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a storage profile.

        Args:
            farm_id: The farm ID to update.
            storage_profile_id: The storage profile ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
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
            self._with_raw_response.update_storage_profile(
                farm_id,
                storage_profile_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StorageProfilesWithRawResponse:
        return self._with_raw_response


class AsyncStorageProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStorageProfilesWithRawResponse(client, server, auth)

    async def create_storage_profile(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStorageProfileResponse:
        """Creates a storage profile that specifies the operating system, file type, and file location of resources used
        on a farm.

        Args:
            farm_id: The farm ID of the farm to connect to the storage profile.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_storage_profile(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a storage profile.

        Args:
            farm_id: The farm ID of the farm from which to remove the storage profile.
            storage_profile_id: The storage profile ID of the storage profile to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ThrottlingException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_storage_profile(
                farm_id, storage_profile_id, request_options=request_options
            ),
        )

    async def get_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetStorageProfileResponse:
        """Gets a storage profile.

        Args:
            farm_id: The farm ID for the storage profile.
            storage_profile_id: The storage profile ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_storage_profile(
                farm_id, storage_profile_id, request_options=request_options
            ),
        )

    async def get_storage_profile_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        storage_profile_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStorageProfileForQueueResponse:
        """Gets a storage profile for a queue.

        Args:
            farm_id: The farm ID for the queue in storage profile.
            queue_id: The queue ID the queue in the storage profile.
            storage_profile_id: The storage profile ID for the storage profile in the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_storage_profile_for_queue(
                farm_id, queue_id, storage_profile_id, request_options=request_options
            ),
        )

    async def list_storage_profiles(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStorageProfilesResponse:
        """Lists storage profiles.

        Args:
            farm_id: The farm ID of the storage profile.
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
            await self._with_raw_response.list_storage_profiles(
                farm_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_storage_profiles_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStorageProfilesForQueueResponse:
        """Lists storage profiles for a queue.

        Args:
            farm_id: The farm ID of the queue's storage profile.
            queue_id: The queue ID for the storage profile.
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
            await self._with_raw_response.list_storage_profiles_for_queue(
                farm_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_storage_profile(
        self,
        farm_id: str,
        storage_profile_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsStorageProfiles20231012RequestUpdateStorageProfile
            | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a storage profile.

        Args:
            farm_id: The farm ID to update.
            storage_profile_id: The storage profile ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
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
            await self._with_raw_response.update_storage_profile(
                farm_id,
                storage_profile_id,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStorageProfilesWithRawResponse:
        return self._with_raw_response


class StorageProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_storage_profile(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStorageProfileResponse, CreateStorageProfileErrorBody]:
        """Creates a storage profile that specifies the operating system, file type, and file location of resources used
        on a farm.

        Args:
            farm_id: The farm ID of the farm to connect to the storage profile.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStorageProfileResponse],
            error_mapper=create_storage_profile_error_mapper,
            request_options=request_options,
        )

    def delete_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteStorageProfileErrorBody]:
        """Deletes a storage profile.

        Args:
            farm_id: The farm ID of the farm from which to remove the storage profile.
            storage_profile_id: The storage profile ID of the storage profile to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("storageProfileId", storage_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_storage_profile_error_mapper,
            request_options=request_options,
        )

    def get_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStorageProfileResponse, GetStorageProfileErrorBody]:
        """Gets a storage profile.

        Args:
            farm_id: The farm ID for the storage profile.
            storage_profile_id: The storage profile ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("storageProfileId", storage_profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStorageProfileResponse],
            error_mapper=get_storage_profile_error_mapper,
            request_options=request_options,
        )

    def get_storage_profile_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        storage_profile_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStorageProfileForQueueResponse, GetStorageProfileForQueueErrorBody]:
        """Gets a storage profile for a queue.

        Args:
            farm_id: The farm ID for the queue in storage profile.
            queue_id: The queue ID the queue in the storage profile.
            storage_profile_id: The storage profile ID for the storage profile in the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/storage-profiles/{storageProfileId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("storageProfileId", storage_profile_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStorageProfileForQueueResponse],
            error_mapper=get_storage_profile_for_queue_error_mapper,
            request_options=request_options,
        )

    def list_storage_profiles(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStorageProfilesResponse, ListStorageProfilesErrorBody]:
        """Lists storage profiles.

        Args:
            farm_id: The farm ID of the storage profile.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStorageProfilesResponse],
            error_mapper=list_storage_profiles_error_mapper,
            request_options=request_options,
        )

    def list_storage_profiles_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStorageProfilesForQueueResponse, ListStorageProfilesForQueueErrorBody]:
        """Lists storage profiles for a queue.

        Args:
            farm_id: The farm ID of the queue's storage profile.
            queue_id: The queue ID for the storage profile.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/storage-profiles"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStorageProfilesForQueueResponse],
            error_mapper=list_storage_profiles_for_queue_error_mapper,
            request_options=request_options,
        )

    def update_storage_profile(
        self,
        farm_id: str,
        storage_profile_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsStorageProfiles20231012RequestUpdateStorageProfile
            | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStorageProfileErrorBody]:
        """Updates a storage profile.

        Args:
            farm_id: The farm ID to update.
            storage_profile_id: The storage profile ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("storageProfileId", storage_profile_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsStorageProfiles20231012RequestUpdateStorageProfile
                    | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_storage_profile_error_mapper,
            request_options=request_options,
        )


class AsyncStorageProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_storage_profile(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStorageProfileResponse, CreateStorageProfileErrorBody]:
        """Creates a storage profile that specifies the operating system, file type, and file location of resources used
        on a farm.

        Args:
            farm_id: The farm ID of the farm to connect to the storage profile.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStorageProfileResponse],
            error_mapper=create_storage_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteStorageProfileErrorBody]:
        """Deletes a storage profile.

        Args:
            farm_id: The farm ID of the farm from which to remove the storage profile.
            storage_profile_id: The storage profile ID of the storage profile to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("storageProfileId", storage_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_storage_profile_error_mapper,
            request_options=request_options,
        )

    async def get_storage_profile(
        self, farm_id: str, storage_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetStorageProfileResponse, GetStorageProfileErrorBody]:
        """Gets a storage profile.

        Args:
            farm_id: The farm ID for the storage profile.
            storage_profile_id: The storage profile ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("storageProfileId", storage_profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStorageProfileResponse],
            error_mapper=get_storage_profile_error_mapper,
            request_options=request_options,
        )

    async def get_storage_profile_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        storage_profile_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStorageProfileForQueueResponse, GetStorageProfileForQueueErrorBody]:
        """Gets a storage profile for a queue.

        Args:
            farm_id: The farm ID for the queue in storage profile.
            queue_id: The queue ID the queue in the storage profile.
            storage_profile_id: The storage profile ID for the storage profile in the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/storage-profiles/{storageProfileId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("storageProfileId", storage_profile_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStorageProfileForQueueResponse],
            error_mapper=get_storage_profile_for_queue_error_mapper,
            request_options=request_options,
        )

    async def list_storage_profiles(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStorageProfilesResponse, ListStorageProfilesErrorBody]:
        """Lists storage profiles.

        Args:
            farm_id: The farm ID of the storage profile.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStorageProfilesResponse],
            error_mapper=list_storage_profiles_error_mapper,
            request_options=request_options,
        )

    async def list_storage_profiles_for_queue(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStorageProfilesForQueueResponse, ListStorageProfilesForQueueErrorBody]:
        """Lists storage profiles for a queue.

        Args:
            farm_id: The farm ID of the queue's storage profile.
            queue_id: The queue ID for the storage profile.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/storage-profiles"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStorageProfilesForQueueResponse],
            error_mapper=list_storage_profiles_for_queue_error_mapper,
            request_options=request_options,
        )

    async def update_storage_profile(
        self,
        farm_id: str,
        storage_profile_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: (
            FarmsStorageProfiles20231012RequestUpdateStorageProfile
            | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStorageProfileErrorBody]:
        """Updates a storage profile.

        Args:
            farm_id: The farm ID to update.
            storage_profile_id: The storage profile ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("storageProfileId", storage_profile_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    FarmsStorageProfiles20231012RequestUpdateStorageProfile
                    | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_storage_profile_error_mapper,
            request_options=request_options,
        )
