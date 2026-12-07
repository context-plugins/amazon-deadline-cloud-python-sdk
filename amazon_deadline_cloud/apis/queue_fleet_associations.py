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
from ..errors.create_queue_fleet_association_error import (
    CreateQueueFleetAssociationErrorBody,
    create_queue_fleet_association_error_mapper,
)
from ..errors.delete_queue_fleet_association_error import (
    DeleteQueueFleetAssociationErrorBody,
    delete_queue_fleet_association_error_mapper,
)
from ..errors.get_queue_fleet_association_error import (
    GetQueueFleetAssociationErrorBody,
    get_queue_fleet_association_error_mapper,
)
from ..errors.list_queue_fleet_associations_error import (
    ListQueueFleetAssociationsErrorBody,
    list_queue_fleet_associations_error_mapper,
)
from ..errors.update_queue_fleet_association_error import (
    UpdateQueueFleetAssociationErrorBody,
    update_queue_fleet_association_error_mapper,
)
from ..models.farms_queue_fleet_associations20231012_request import (
    FarmsQueueFleetAssociations20231012Request,
    FarmsQueueFleetAssociations20231012RequestDict,
)
from ..models.farms_queue_fleet_associations_fleet_id20231012_request import (
    FarmsQueueFleetAssociationsFleetId20231012Request,
    FarmsQueueFleetAssociationsFleetId20231012RequestDict,
)
from ..models.get_queue_fleet_association_response import GetQueueFleetAssociationResponse
from ..models.list_queue_fleet_associations_response import ListQueueFleetAssociationsResponse
from ..server.server import Server


class QueueFleetAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueueFleetAssociationsWithRawResponse(client, server, auth)

    def create_queue_fleet_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an association between a queue and a fleet.

        Args:
            farm_id: The ID of the farm that the queue and fleet belong to.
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
            self._with_raw_response.create_queue_fleet_association(farm_id, body=body, request_options=request_options)
        )

    def delete_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that holds the queue-fleet association.
            queue_id: The queue ID of the queue-fleet association.
            fleet_id: The fleet ID of the queue-fleet association.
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
            self._with_raw_response.delete_queue_fleet_association(
                farm_id, queue_id, fleet_id, request_options=request_options
            ),
        )

    def get_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetQueueFleetAssociationResponse:
        """Gets a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that contains the queue-fleet association.
            queue_id: The queue ID for the queue-fleet association.
            fleet_id: The fleet ID for the queue-fleet association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_queue_fleet_association(
                farm_id, queue_id, fleet_id, request_options=request_options
            ),
        )

    def list_queue_fleet_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        fleet_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueueFleetAssociationsResponse:
        """Lists queue-fleet associations.

        Args:
            farm_id: The farm ID for the queue-fleet association list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            queue_id: The queue ID for the queue-fleet association list.
            fleet_id: The fleet ID for the queue-fleet association list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_queue_fleet_associations(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                queue_id=queue_id,
                fleet_id=fleet_id,
                request_options=request_options,
            ),
        )

    def update_queue_fleet_association(
        self,
        farm_id: str,
        queue_id: str,
        fleet_id: str,
        *,
        body: (
            FarmsQueueFleetAssociationsFleetId20231012Request
            | FarmsQueueFleetAssociationsFleetId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a queue-fleet association.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            fleet_id: The fleet ID to update.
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
            self._with_raw_response.update_queue_fleet_association(
                farm_id, queue_id, fleet_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> QueueFleetAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncQueueFleetAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueueFleetAssociationsWithRawResponse(client, server, auth)

    async def create_queue_fleet_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an association between a queue and a fleet.

        Args:
            farm_id: The ID of the farm that the queue and fleet belong to.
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
            await self._with_raw_response.create_queue_fleet_association(
                farm_id, body=body, request_options=request_options
            ),
        )

    async def delete_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that holds the queue-fleet association.
            queue_id: The queue ID of the queue-fleet association.
            fleet_id: The fleet ID of the queue-fleet association.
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
            await self._with_raw_response.delete_queue_fleet_association(
                farm_id, queue_id, fleet_id, request_options=request_options
            ),
        )

    async def get_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetQueueFleetAssociationResponse:
        """Gets a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that contains the queue-fleet association.
            queue_id: The queue ID for the queue-fleet association.
            fleet_id: The fleet ID for the queue-fleet association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_queue_fleet_association(
                farm_id, queue_id, fleet_id, request_options=request_options
            ),
        )

    async def list_queue_fleet_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        fleet_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueueFleetAssociationsResponse:
        """Lists queue-fleet associations.

        Args:
            farm_id: The farm ID for the queue-fleet association list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            queue_id: The queue ID for the queue-fleet association list.
            fleet_id: The fleet ID for the queue-fleet association list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_queue_fleet_associations(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                queue_id=queue_id,
                fleet_id=fleet_id,
                request_options=request_options,
            ),
        )

    async def update_queue_fleet_association(
        self,
        farm_id: str,
        queue_id: str,
        fleet_id: str,
        *,
        body: (
            FarmsQueueFleetAssociationsFleetId20231012Request
            | FarmsQueueFleetAssociationsFleetId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a queue-fleet association.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            fleet_id: The fleet ID to update.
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
            await self._with_raw_response.update_queue_fleet_association(
                farm_id, queue_id, fleet_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQueueFleetAssociationsWithRawResponse:
        return self._with_raw_response


class QueueFleetAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_queue_fleet_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateQueueFleetAssociationErrorBody]:
        """Creates an association between a queue and a fleet.

        Args:
            farm_id: The ID of the farm that the queue and fleet belong to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-fleet-associations"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_queue_fleet_association_error_mapper,
            request_options=request_options,
        )

    def delete_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteQueueFleetAssociationErrorBody]:
        """Deletes a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that holds the queue-fleet association.
            queue_id: The queue ID of the queue-fleet association.
            fleet_id: The fleet ID of the queue-fleet association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("fleetId", fleet_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_queue_fleet_association_error_mapper,
            request_options=request_options,
        )

    def get_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueueFleetAssociationResponse, GetQueueFleetAssociationErrorBody]:
        """Gets a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that contains the queue-fleet association.
            queue_id: The queue ID for the queue-fleet association.
            fleet_id: The fleet ID for the queue-fleet association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("fleetId", fleet_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetQueueFleetAssociationResponse],
            error_mapper=get_queue_fleet_association_error_mapper,
            request_options=request_options,
        )

    def list_queue_fleet_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        fleet_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueFleetAssociationsResponse, ListQueueFleetAssociationsErrorBody]:
        """Lists queue-fleet associations.

        Args:
            farm_id: The farm ID for the queue-fleet association list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            queue_id: The queue ID for the queue-fleet association list.
            fleet_id: The fleet ID for the queue-fleet association list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-fleet-associations"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("queueId", queue_id),
                param[str | None]("fleetId", fleet_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueueFleetAssociationsResponse],
            error_mapper=list_queue_fleet_associations_error_mapper,
            request_options=request_options,
        )

    def update_queue_fleet_association(
        self,
        farm_id: str,
        queue_id: str,
        fleet_id: str,
        *,
        body: (
            FarmsQueueFleetAssociationsFleetId20231012Request
            | FarmsQueueFleetAssociationsFleetId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueFleetAssociationErrorBody]:
        """Updates a queue-fleet association.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            fleet_id: The fleet ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("fleetId", fleet_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsQueueFleetAssociationsFleetId20231012Request
                    | FarmsQueueFleetAssociationsFleetId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_queue_fleet_association_error_mapper,
            request_options=request_options,
        )


class AsyncQueueFleetAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_queue_fleet_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateQueueFleetAssociationErrorBody]:
        """Creates an association between a queue and a fleet.

        Args:
            farm_id: The ID of the farm that the queue and fleet belong to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-fleet-associations"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_queue_fleet_association_error_mapper,
            request_options=request_options,
        )

    async def delete_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteQueueFleetAssociationErrorBody]:
        """Deletes a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that holds the queue-fleet association.
            queue_id: The queue ID of the queue-fleet association.
            fleet_id: The fleet ID of the queue-fleet association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("fleetId", fleet_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_queue_fleet_association_error_mapper,
            request_options=request_options,
        )

    async def get_queue_fleet_association(
        self, farm_id: str, queue_id: str, fleet_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueueFleetAssociationResponse, GetQueueFleetAssociationErrorBody]:
        """Gets a queue-fleet association.

        Args:
            farm_id: The farm ID of the farm that contains the queue-fleet association.
            queue_id: The queue ID for the queue-fleet association.
            fleet_id: The fleet ID for the queue-fleet association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("fleetId", fleet_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetQueueFleetAssociationResponse],
            error_mapper=get_queue_fleet_association_error_mapper,
            request_options=request_options,
        )

    async def list_queue_fleet_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        fleet_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueFleetAssociationsResponse, ListQueueFleetAssociationsErrorBody]:
        """Lists queue-fleet associations.

        Args:
            farm_id: The farm ID for the queue-fleet association list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            queue_id: The queue ID for the queue-fleet association list.
            fleet_id: The fleet ID for the queue-fleet association list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-fleet-associations"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("queueId", queue_id),
                param[str | None]("fleetId", fleet_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueueFleetAssociationsResponse],
            error_mapper=list_queue_fleet_associations_error_mapper,
            request_options=request_options,
        )

    async def update_queue_fleet_association(
        self,
        farm_id: str,
        queue_id: str,
        fleet_id: str,
        *,
        body: (
            FarmsQueueFleetAssociationsFleetId20231012Request
            | FarmsQueueFleetAssociationsFleetId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueFleetAssociationErrorBody]:
        """Updates a queue-fleet association.

        Args:
            farm_id: The farm ID to update.
            queue_id: The queue ID to update.
            fleet_id: The fleet ID to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("fleetId", fleet_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsQueueFleetAssociationsFleetId20231012Request
                    | FarmsQueueFleetAssociationsFleetId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_queue_fleet_association_error_mapper,
            request_options=request_options,
        )
