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
from ..errors.create_queue_limit_association_error import (
    CreateQueueLimitAssociationErrorBody,
    create_queue_limit_association_error_mapper,
)
from ..errors.delete_queue_limit_association_error import (
    DeleteQueueLimitAssociationErrorBody,
    delete_queue_limit_association_error_mapper,
)
from ..errors.get_queue_limit_association_error import (
    GetQueueLimitAssociationErrorBody,
    get_queue_limit_association_error_mapper,
)
from ..errors.list_queue_limit_associations_error import (
    ListQueueLimitAssociationsErrorBody,
    list_queue_limit_associations_error_mapper,
)
from ..errors.update_queue_limit_association_error import (
    UpdateQueueLimitAssociationErrorBody,
    update_queue_limit_association_error_mapper,
)
from ..models.farms_queue_limit_associations20231012_request import (
    FarmsQueueLimitAssociations20231012Request,
    FarmsQueueLimitAssociations20231012RequestDict,
)
from ..models.farms_queue_limit_associations_limit_id20231012_request import (
    FarmsQueueLimitAssociationsLimitId20231012Request,
    FarmsQueueLimitAssociationsLimitId20231012RequestDict,
)
from ..models.get_queue_limit_association_response import GetQueueLimitAssociationResponse
from ..models.list_queue_limit_associations_response import ListQueueLimitAssociationsResponse
from ..server.server import Server


class QueueLimitAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueueLimitAssociationsWithRawResponse(client, server, auth)

    def create_queue_limit_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a limit with a particular queue. After the limit is associated, all workers for jobs that specify
        the limit associated with the queue are subject to the limit. You can't associate two limits with the same
        amountRequirementName to the same queue.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to associate.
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
            self._with_raw_response.create_queue_limit_association(farm_id, body=body, request_options=request_options)
        )

    def delete_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the association between a queue and a limit. You must use the UpdateQueueLimitAssociation operation
        to set the status to STOP_LIMIT_USAGE_AND_COMPLETE_TASKS or STOP_LIMIT_USAGE_AND_CANCEL_TASKS. The status does
        not change immediately. Use the GetQueueLimitAssociation operation to see if the status changed to STOPPED
        before deleting the association.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to disassociate.
            queue_id: The unique identifier of the queue to disassociate.
            limit_id: The unique identifier of the limit to disassociate.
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
            self._with_raw_response.delete_queue_limit_association(
                farm_id, queue_id, limit_id, request_options=request_options
            ),
        )

    def get_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetQueueLimitAssociationResponse:
        """Gets information about a specific association between a queue and a limit.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queue and limit.
            queue_id: The unique identifier of the queue associated with the limit.
            limit_id: The unique identifier of the limit associated with the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_queue_limit_association(
                farm_id, queue_id, limit_id, request_options=request_options
            ),
        )

    def list_queue_limit_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        limit_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueueLimitAssociationsResponse:
        """Gets a list of the associations between queues and limits defined in a farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits and associations.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of associations to return in each page of results.
            queue_id: Specifies that the operation should return only the queue limit associations for the specified
                queue. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            limit_id: Specifies that the operation should return only the queue limit associations for the specified
                limit. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_queue_limit_associations(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                queue_id=queue_id,
                limit_id=limit_id,
                request_options=request_options,
            ),
        )

    def update_queue_limit_association(
        self,
        farm_id: str,
        queue_id: str,
        limit_id: str,
        *,
        body: (
            FarmsQueueLimitAssociationsLimitId20231012Request
            | FarmsQueueLimitAssociationsLimitId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the status of the queue. If you set the status to one of the STOP_LIMIT_USAGE* values, there will be
        a delay before the status transitions to the STOPPED state.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queues and limits.
            queue_id: The unique identifier of the queue associated to the limit.
            limit_id: The unique identifier of the limit associated to the queue.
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
            self._with_raw_response.update_queue_limit_association(
                farm_id, queue_id, limit_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> QueueLimitAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncQueueLimitAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueueLimitAssociationsWithRawResponse(client, server, auth)

    async def create_queue_limit_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a limit with a particular queue. After the limit is associated, all workers for jobs that specify
        the limit associated with the queue are subject to the limit. You can't associate two limits with the same
        amountRequirementName to the same queue.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to associate.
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
            await self._with_raw_response.create_queue_limit_association(
                farm_id, body=body, request_options=request_options
            ),
        )

    async def delete_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the association between a queue and a limit. You must use the UpdateQueueLimitAssociation operation
        to set the status to STOP_LIMIT_USAGE_AND_COMPLETE_TASKS or STOP_LIMIT_USAGE_AND_CANCEL_TASKS. The status does
        not change immediately. Use the GetQueueLimitAssociation operation to see if the status changed to STOPPED
        before deleting the association.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to disassociate.
            queue_id: The unique identifier of the queue to disassociate.
            limit_id: The unique identifier of the limit to disassociate.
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
            await self._with_raw_response.delete_queue_limit_association(
                farm_id, queue_id, limit_id, request_options=request_options
            ),
        )

    async def get_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetQueueLimitAssociationResponse:
        """Gets information about a specific association between a queue and a limit.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queue and limit.
            queue_id: The unique identifier of the queue associated with the limit.
            limit_id: The unique identifier of the limit associated with the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_queue_limit_association(
                farm_id, queue_id, limit_id, request_options=request_options
            ),
        )

    async def list_queue_limit_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        limit_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueueLimitAssociationsResponse:
        """Gets a list of the associations between queues and limits defined in a farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits and associations.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of associations to return in each page of results.
            queue_id: Specifies that the operation should return only the queue limit associations for the specified
                queue. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            limit_id: Specifies that the operation should return only the queue limit associations for the specified
                limit. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_queue_limit_associations(
                farm_id,
                next_token=next_token,
                max_results=max_results,
                queue_id=queue_id,
                limit_id=limit_id,
                request_options=request_options,
            ),
        )

    async def update_queue_limit_association(
        self,
        farm_id: str,
        queue_id: str,
        limit_id: str,
        *,
        body: (
            FarmsQueueLimitAssociationsLimitId20231012Request
            | FarmsQueueLimitAssociationsLimitId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the status of the queue. If you set the status to one of the STOP_LIMIT_USAGE* values, there will be
        a delay before the status transitions to the STOPPED state.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queues and limits.
            queue_id: The unique identifier of the queue associated to the limit.
            limit_id: The unique identifier of the limit associated to the queue.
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
            await self._with_raw_response.update_queue_limit_association(
                farm_id, queue_id, limit_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQueueLimitAssociationsWithRawResponse:
        return self._with_raw_response


class QueueLimitAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_queue_limit_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateQueueLimitAssociationErrorBody]:
        """Associates a limit with a particular queue. After the limit is associated, all workers for jobs that specify
        the limit associated with the queue are subject to the limit. You can't associate two limits with the same
        amountRequirementName to the same queue.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to associate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-limit-associations"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_queue_limit_association_error_mapper,
            request_options=request_options,
        )

    def delete_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteQueueLimitAssociationErrorBody]:
        """Removes the association between a queue and a limit. You must use the UpdateQueueLimitAssociation operation
        to set the status to STOP_LIMIT_USAGE_AND_COMPLETE_TASKS or STOP_LIMIT_USAGE_AND_CANCEL_TASKS. The status does
        not change immediately. Use the GetQueueLimitAssociation operation to see if the status changed to STOPPED
        before deleting the association.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to disassociate.
            queue_id: The unique identifier of the queue to disassociate.
            limit_id: The unique identifier of the limit to disassociate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("limitId", limit_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_queue_limit_association_error_mapper,
            request_options=request_options,
        )

    def get_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueueLimitAssociationResponse, GetQueueLimitAssociationErrorBody]:
        """Gets information about a specific association between a queue and a limit.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queue and limit.
            queue_id: The unique identifier of the queue associated with the limit.
            limit_id: The unique identifier of the limit associated with the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("limitId", limit_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetQueueLimitAssociationResponse],
            error_mapper=get_queue_limit_association_error_mapper,
            request_options=request_options,
        )

    def list_queue_limit_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        limit_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueLimitAssociationsResponse, ListQueueLimitAssociationsErrorBody]:
        """Gets a list of the associations between queues and limits defined in a farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits and associations.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of associations to return in each page of results.
            queue_id: Specifies that the operation should return only the queue limit associations for the specified
                queue. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            limit_id: Specifies that the operation should return only the queue limit associations for the specified
                limit. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-limit-associations"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("queueId", queue_id),
                param[str | None]("limitId", limit_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueueLimitAssociationsResponse],
            error_mapper=list_queue_limit_associations_error_mapper,
            request_options=request_options,
        )

    def update_queue_limit_association(
        self,
        farm_id: str,
        queue_id: str,
        limit_id: str,
        *,
        body: (
            FarmsQueueLimitAssociationsLimitId20231012Request
            | FarmsQueueLimitAssociationsLimitId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueLimitAssociationErrorBody]:
        """Updates the status of the queue. If you set the status to one of the STOP_LIMIT_USAGE* values, there will be
        a delay before the status transitions to the STOPPED state.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queues and limits.
            queue_id: The unique identifier of the queue associated to the limit.
            limit_id: The unique identifier of the limit associated to the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("limitId", limit_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsQueueLimitAssociationsLimitId20231012Request
                    | FarmsQueueLimitAssociationsLimitId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_queue_limit_association_error_mapper,
            request_options=request_options,
        )


class AsyncQueueLimitAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_queue_limit_association(
        self,
        farm_id: str,
        *,
        body: FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateQueueLimitAssociationErrorBody]:
        """Associates a limit with a particular queue. After the limit is associated, all workers for jobs that specify
        the limit associated with the queue are subject to the limit. You can't associate two limits with the same
        amountRequirementName to the same queue.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to associate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-limit-associations"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_queue_limit_association_error_mapper,
            request_options=request_options,
        )

    async def delete_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteQueueLimitAssociationErrorBody]:
        """Removes the association between a queue and a limit. You must use the UpdateQueueLimitAssociation operation
        to set the status to STOP_LIMIT_USAGE_AND_COMPLETE_TASKS or STOP_LIMIT_USAGE_AND_CANCEL_TASKS. The status does
        not change immediately. Use the GetQueueLimitAssociation operation to see if the status changed to STOPPED
        before deleting the association.

        Args:
            farm_id: The unique identifier of the farm that contains the queue and limit to disassociate.
            queue_id: The unique identifier of the queue to disassociate.
            limit_id: The unique identifier of the limit to disassociate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("limitId", limit_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_queue_limit_association_error_mapper,
            request_options=request_options,
        )

    async def get_queue_limit_association(
        self, farm_id: str, queue_id: str, limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueueLimitAssociationResponse, GetQueueLimitAssociationErrorBody]:
        """Gets information about a specific association between a queue and a limit.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queue and limit.
            queue_id: The unique identifier of the queue associated with the limit.
            limit_id: The unique identifier of the limit associated with the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("limitId", limit_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetQueueLimitAssociationResponse],
            error_mapper=get_queue_limit_association_error_mapper,
            request_options=request_options,
        )

    async def list_queue_limit_associations(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        queue_id: str | None = None,
        limit_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueLimitAssociationsResponse, ListQueueLimitAssociationsErrorBody]:
        """Gets a list of the associations between queues and limits defined in a farm.

        Args:
            farm_id: The unique identifier of the farm that contains the limits and associations.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of associations to return in each page of results.
            queue_id: Specifies that the operation should return only the queue limit associations for the specified
                queue. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            limit_id: Specifies that the operation should return only the queue limit associations for the specified
                limit. If you specify both the queueId and the limitId, only the specified limit is returned if it
                exists.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queue-limit-associations"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("queueId", queue_id),
                param[str | None]("limitId", limit_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueueLimitAssociationsResponse],
            error_mapper=list_queue_limit_associations_error_mapper,
            request_options=request_options,
        )

    async def update_queue_limit_association(
        self,
        farm_id: str,
        queue_id: str,
        limit_id: str,
        *,
        body: (
            FarmsQueueLimitAssociationsLimitId20231012Request
            | FarmsQueueLimitAssociationsLimitId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateQueueLimitAssociationErrorBody]:
        """Updates the status of the queue. If you set the status to one of the STOP_LIMIT_USAGE* values, there will be
        a delay before the status transitions to the STOPPED state.

        Args:
            farm_id: The unique identifier of the farm that contains the associated queues and limits.
            queue_id: The unique identifier of the queue associated to the limit.
            limit_id: The unique identifier of the limit associated to the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("limitId", limit_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsQueueLimitAssociationsLimitId20231012Request
                    | FarmsQueueLimitAssociationsLimitId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_queue_limit_association_error_mapper,
            request_options=request_options,
        )
