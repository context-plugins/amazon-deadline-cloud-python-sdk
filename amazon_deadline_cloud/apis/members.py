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
from ..errors.associate_member_to_farm_error import (
    AssociateMemberToFarmErrorBody,
    associate_member_to_farm_error_mapper,
)
from ..errors.associate_member_to_fleet_error import (
    AssociateMemberToFleetErrorBody,
    associate_member_to_fleet_error_mapper,
)
from ..errors.associate_member_to_job_error import AssociateMemberToJobErrorBody, associate_member_to_job_error_mapper
from ..errors.associate_member_to_queue_error import (
    AssociateMemberToQueueErrorBody,
    associate_member_to_queue_error_mapper,
)
from ..errors.disassociate_member_from_farm_error import (
    DisassociateMemberFromFarmErrorBody,
    disassociate_member_from_farm_error_mapper,
)
from ..errors.disassociate_member_from_fleet_error import (
    DisassociateMemberFromFleetErrorBody,
    disassociate_member_from_fleet_error_mapper,
)
from ..errors.disassociate_member_from_job_error import (
    DisassociateMemberFromJobErrorBody,
    disassociate_member_from_job_error_mapper,
)
from ..errors.disassociate_member_from_queue_error import (
    DisassociateMemberFromQueueErrorBody,
    disassociate_member_from_queue_error_mapper,
)
from ..errors.list_farm_members_error import ListFarmMembersErrorBody, list_farm_members_error_mapper
from ..errors.list_fleet_members_error import ListFleetMembersErrorBody, list_fleet_members_error_mapper
from ..errors.list_job_members_error import ListJobMembersErrorBody, list_job_members_error_mapper
from ..errors.list_queue_members_error import ListQueueMembersErrorBody, list_queue_members_error_mapper
from ..models.farms_fleets_members_principal_id20231012_request import (
    FarmsFleetsMembersPrincipalId20231012Request,
    FarmsFleetsMembersPrincipalId20231012RequestDict,
)
from ..models.farms_members20231012_request import FarmsMembers20231012Request, FarmsMembers20231012RequestDict
from ..models.farms_queues_jobs_job_id_members_principal_id20231012_request import (
    FarmsQueuesJobsJobIdMembersPrincipalId20231012Request,
    FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict,
)
from ..models.farms_queues_members_principal_id20231012_request import (
    FarmsQueuesMembersPrincipalId20231012Request,
    FarmsQueuesMembersPrincipalId20231012RequestDict,
)
from ..models.list_farm_members_response import ListFarmMembersResponse
from ..models.list_fleet_members_response import ListFleetMembersResponse
from ..models.list_job_members_response import ListJobMembersResponse
from ..models.list_queue_members_response import ListQueueMembersResponse
from ..server.server import Server


class Members:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MembersWithRawResponse(client, server, auth)

    def associate_member_to_farm(
        self,
        farm_id: str,
        principal_id: str,
        *,
        body: FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a farm membership level to a member.

        Args:
            farm_id: The ID of the farm to associate with the member.
            principal_id: The member's principal ID to associate with the farm.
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
            self._with_raw_response.associate_member_to_farm(
                farm_id, principal_id, body=body, request_options=request_options
            ),
        )

    def associate_member_to_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        principal_id: str,
        *,
        body: (
            FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a fleet membership level to a member.

        Args:
            farm_id: The farm ID of the fleet to associate with the member.
            fleet_id: The ID of the fleet to associate with a member.
            principal_id: The member's principal ID to associate with a fleet.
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
            self._with_raw_response.associate_member_to_fleet(
                farm_id, fleet_id, principal_id, body=body, request_options=request_options
            ),
        )

    def associate_member_to_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdMembersPrincipalId20231012Request
            | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a job membership level to a member

        Args:
            farm_id: The farm ID of the job to associate with the member.
            queue_id: The queue ID to associate to the member.
            job_id: The job ID to associate with the member.
            principal_id: The member's principal ID to associate with the job.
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
            self._with_raw_response.associate_member_to_job(
                farm_id, queue_id, job_id, principal_id, body=body, request_options=request_options
            ),
        )

    def associate_member_to_queue(
        self,
        farm_id: str,
        queue_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a queue membership level to a member

        Args:
            farm_id: The farm ID of the queue to associate with the member.
            queue_id: The ID of the queue to associate to the member.
            principal_id: The member's principal ID to associate with the queue.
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
            self._with_raw_response.associate_member_to_queue(
                farm_id, queue_id, principal_id, body=body, request_options=request_options
            ),
        )

    def disassociate_member_from_farm(
        self, farm_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a member from a farm.

        Args:
            farm_id: The farm ID of the farm to disassociate from the member.
            principal_id: A member's principal ID to disassociate from a farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_member_from_farm(
                farm_id, principal_id, request_options=request_options
            ),
        )

    def disassociate_member_from_fleet(
        self, farm_id: str, fleet_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a member from a fleet.

        Args:
            farm_id: The farm ID of the fleet to disassociate a member from.
            fleet_id: The fleet ID of the fleet to from which to disassociate a member.
            principal_id: A member's principal ID to disassociate from a fleet.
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
            self._with_raw_response.disassociate_member_from_fleet(
                farm_id, fleet_id, principal_id, request_options=request_options
            ),
        )

    def disassociate_member_from_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a member from a job.

        Args:
            farm_id: The farm ID for the job to disassociate from the member.
            queue_id: The queue ID connected to a job for which you're disassociating a member.
            job_id: The job ID to disassociate from a member in a job.
            principal_id: A member's principal ID to disassociate from a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_member_from_job(
                farm_id, queue_id, job_id, principal_id, request_options=request_options
            ),
        )

    def disassociate_member_from_queue(
        self, farm_id: str, queue_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a member from a queue.

        Args:
            farm_id: The farm ID for the queue to disassociate from a member.
            queue_id: The queue ID of the queue in which you're disassociating from a member.
            principal_id: A member's principal ID to disassociate from a queue.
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
            self._with_raw_response.disassociate_member_from_queue(
                farm_id, queue_id, principal_id, request_options=request_options
            ),
        )

    def list_farm_members(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFarmMembersResponse:
        """Lists the members of a farm.

        Args:
            farm_id: The farm ID.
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
            self._with_raw_response.list_farm_members(
                farm_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_fleet_members(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFleetMembersResponse:
        """Lists fleet members.

        Args:
            farm_id: The farm ID of the fleet.
            fleet_id: The fleet ID to include on the list.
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
            self._with_raw_response.list_fleet_members(
                farm_id, fleet_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_job_members(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobMembersResponse:
        """Lists members on a job.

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
            self._with_raw_response.list_job_members(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_queue_members(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueueMembersResponse:
        """Lists the members in a queue.

        Args:
            farm_id: The farm ID for the queue.
            queue_id: The queue ID to include on the list.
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
            self._with_raw_response.list_queue_members(
                farm_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MembersWithRawResponse:
        return self._with_raw_response


class AsyncMembers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMembersWithRawResponse(client, server, auth)

    async def associate_member_to_farm(
        self,
        farm_id: str,
        principal_id: str,
        *,
        body: FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a farm membership level to a member.

        Args:
            farm_id: The ID of the farm to associate with the member.
            principal_id: The member's principal ID to associate with the farm.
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
            await self._with_raw_response.associate_member_to_farm(
                farm_id, principal_id, body=body, request_options=request_options
            ),
        )

    async def associate_member_to_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        principal_id: str,
        *,
        body: (
            FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a fleet membership level to a member.

        Args:
            farm_id: The farm ID of the fleet to associate with the member.
            fleet_id: The ID of the fleet to associate with a member.
            principal_id: The member's principal ID to associate with a fleet.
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
            await self._with_raw_response.associate_member_to_fleet(
                farm_id, fleet_id, principal_id, body=body, request_options=request_options
            ),
        )

    async def associate_member_to_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdMembersPrincipalId20231012Request
            | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a job membership level to a member

        Args:
            farm_id: The farm ID of the job to associate with the member.
            queue_id: The queue ID to associate to the member.
            job_id: The job ID to associate with the member.
            principal_id: The member's principal ID to associate with the job.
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
            await self._with_raw_response.associate_member_to_job(
                farm_id, queue_id, job_id, principal_id, body=body, request_options=request_options
            ),
        )

    async def associate_member_to_queue(
        self,
        farm_id: str,
        queue_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns a queue membership level to a member

        Args:
            farm_id: The farm ID of the queue to associate with the member.
            queue_id: The ID of the queue to associate to the member.
            principal_id: The member's principal ID to associate with the queue.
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
            await self._with_raw_response.associate_member_to_queue(
                farm_id, queue_id, principal_id, body=body, request_options=request_options
            ),
        )

    async def disassociate_member_from_farm(
        self, farm_id: str, principal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a member from a farm.

        Args:
            farm_id: The farm ID of the farm to disassociate from the member.
            principal_id: A member's principal ID to disassociate from a farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_member_from_farm(
                farm_id, principal_id, request_options=request_options
            ),
        )

    async def disassociate_member_from_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        principal_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a member from a fleet.

        Args:
            farm_id: The farm ID of the fleet to disassociate a member from.
            fleet_id: The fleet ID of the fleet to from which to disassociate a member.
            principal_id: A member's principal ID to disassociate from a fleet.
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
            await self._with_raw_response.disassociate_member_from_fleet(
                farm_id, fleet_id, principal_id, request_options=request_options
            ),
        )

    async def disassociate_member_from_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a member from a job.

        Args:
            farm_id: The farm ID for the job to disassociate from the member.
            queue_id: The queue ID connected to a job for which you're disassociating a member.
            job_id: The job ID to disassociate from a member in a job.
            principal_id: A member's principal ID to disassociate from a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_member_from_job(
                farm_id, queue_id, job_id, principal_id, request_options=request_options
            ),
        )

    async def disassociate_member_from_queue(
        self,
        farm_id: str,
        queue_id: str,
        principal_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a member from a queue.

        Args:
            farm_id: The farm ID for the queue to disassociate from a member.
            queue_id: The queue ID of the queue in which you're disassociating from a member.
            principal_id: A member's principal ID to disassociate from a queue.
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
            await self._with_raw_response.disassociate_member_from_queue(
                farm_id, queue_id, principal_id, request_options=request_options
            ),
        )

    async def list_farm_members(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFarmMembersResponse:
        """Lists the members of a farm.

        Args:
            farm_id: The farm ID.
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
            await self._with_raw_response.list_farm_members(
                farm_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_fleet_members(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFleetMembersResponse:
        """Lists fleet members.

        Args:
            farm_id: The farm ID of the fleet.
            fleet_id: The fleet ID to include on the list.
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
            await self._with_raw_response.list_fleet_members(
                farm_id, fleet_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_job_members(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobMembersResponse:
        """Lists members on a job.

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
            await self._with_raw_response.list_job_members(
                farm_id,
                queue_id,
                job_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_queue_members(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueueMembersResponse:
        """Lists the members in a queue.

        Args:
            farm_id: The farm ID for the queue.
            queue_id: The queue ID to include on the list.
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
            await self._with_raw_response.list_queue_members(
                farm_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMembersWithRawResponse:
        return self._with_raw_response


class MembersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_member_to_farm(
        self,
        farm_id: str,
        principal_id: str,
        *,
        body: FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToFarmErrorBody]:
        """Assigns a farm membership level to a member.

        Args:
            farm_id: The ID of the farm to associate with the member.
            principal_id: The member's principal ID to associate with the farm.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/members/{principalId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("principalId", principal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_farm_error_mapper,
            request_options=request_options,
        )

    def associate_member_to_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        principal_id: str,
        *,
        body: (
            FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToFleetErrorBody]:
        """Assigns a fleet membership level to a member.

        Args:
            farm_id: The farm ID of the fleet to associate with the member.
            fleet_id: The ID of the fleet to associate with a member.
            principal_id: The member's principal ID to associate with a fleet.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_fleet_error_mapper,
            request_options=request_options,
        )

    def associate_member_to_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdMembersPrincipalId20231012Request
            | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToJobErrorBody]:
        """Assigns a job membership level to a member

        Args:
            farm_id: The farm ID of the job to associate with the member.
            queue_id: The queue ID to associate to the member.
            job_id: The job ID to associate with the member.
            principal_id: The member's principal ID to associate with the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members/{principalId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdMembersPrincipalId20231012Request
                    | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_job_error_mapper,
            request_options=request_options,
        )

    def associate_member_to_queue(
        self,
        farm_id: str,
        queue_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToQueueErrorBody]:
        """Assigns a queue membership level to a member

        Args:
            farm_id: The farm ID of the queue to associate with the member.
            queue_id: The ID of the queue to associate to the member.
            principal_id: The member's principal ID to associate with the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_queue_error_mapper,
            request_options=request_options,
        )

    def disassociate_member_from_farm(
        self, farm_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromFarmErrorBody]:
        """Disassociates a member from a farm.

        Args:
            farm_id: The farm ID of the farm to disassociate from the member.
            principal_id: A member's principal ID to disassociate from a farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/members/{principalId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("principalId", principal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_farm_error_mapper,
            request_options=request_options,
        )

    def disassociate_member_from_fleet(
        self, farm_id: str, fleet_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromFleetErrorBody]:
        """Disassociates a member from a fleet.

        Args:
            farm_id: The farm ID of the fleet to disassociate a member from.
            fleet_id: The fleet ID of the fleet to from which to disassociate a member.
            principal_id: A member's principal ID to disassociate from a fleet.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_fleet_error_mapper,
            request_options=request_options,
        )

    def disassociate_member_from_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromJobErrorBody]:
        """Disassociates a member from a job.

        Args:
            farm_id: The farm ID for the job to disassociate from the member.
            queue_id: The queue ID connected to a job for which you're disassociating a member.
            job_id: The job ID to disassociate from a member in a job.
            principal_id: A member's principal ID to disassociate from a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members/{principalId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_job_error_mapper,
            request_options=request_options,
        )

    def disassociate_member_from_queue(
        self, farm_id: str, queue_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromQueueErrorBody]:
        """Disassociates a member from a queue.

        Args:
            farm_id: The farm ID for the queue to disassociate from a member.
            queue_id: The queue ID of the queue in which you're disassociating from a member.
            principal_id: A member's principal ID to disassociate from a queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_queue_error_mapper,
            request_options=request_options,
        )

    def list_farm_members(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFarmMembersResponse, ListFarmMembersErrorBody]:
        """Lists the members of a farm.

        Args:
            farm_id: The farm ID.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/members"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFarmMembersResponse],
            error_mapper=list_farm_members_error_mapper,
            request_options=request_options,
        )

    def list_fleet_members(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFleetMembersResponse, ListFleetMembersErrorBody]:
        """Lists fleet members.

        Args:
            farm_id: The farm ID of the fleet.
            fleet_id: The fleet ID to include on the list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/members"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFleetMembersResponse],
            error_mapper=list_fleet_members_error_mapper,
            request_options=request_options,
        )

    def list_job_members(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobMembersResponse, ListJobMembersErrorBody]:
        """Lists members on a job.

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
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobMembersResponse],
            error_mapper=list_job_members_error_mapper,
            request_options=request_options,
        )

    def list_queue_members(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueMembersResponse, ListQueueMembersErrorBody]:
        """Lists the members in a queue.

        Args:
            farm_id: The farm ID for the queue.
            queue_id: The queue ID to include on the list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/members"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueueMembersResponse],
            error_mapper=list_queue_members_error_mapper,
            request_options=request_options,
        )


class AsyncMembersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_member_to_farm(
        self,
        farm_id: str,
        principal_id: str,
        *,
        body: FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToFarmErrorBody]:
        """Assigns a farm membership level to a member.

        Args:
            farm_id: The ID of the farm to associate with the member.
            principal_id: The member's principal ID to associate with the farm.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/members/{principalId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("principalId", principal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_farm_error_mapper,
            request_options=request_options,
        )

    async def associate_member_to_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        principal_id: str,
        *,
        body: (
            FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToFleetErrorBody]:
        """Assigns a fleet membership level to a member.

        Args:
            farm_id: The farm ID of the fleet to associate with the member.
            fleet_id: The ID of the fleet to associate with a member.
            principal_id: The member's principal ID to associate with a fleet.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_fleet_error_mapper,
            request_options=request_options,
        )

    async def associate_member_to_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesJobsJobIdMembersPrincipalId20231012Request
            | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToJobErrorBody]:
        """Assigns a job membership level to a member

        Args:
            farm_id: The farm ID of the job to associate with the member.
            queue_id: The queue ID to associate to the member.
            job_id: The job ID to associate with the member.
            principal_id: The member's principal ID to associate with the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members/{principalId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FarmsQueuesJobsJobIdMembersPrincipalId20231012Request
                    | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_job_error_mapper,
            request_options=request_options,
        )

    async def associate_member_to_queue(
        self,
        farm_id: str,
        queue_id: str,
        principal_id: str,
        *,
        body: (
            FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMemberToQueueErrorBody]:
        """Assigns a queue membership level to a member

        Args:
            farm_id: The farm ID of the queue to associate with the member.
            queue_id: The ID of the queue to associate to the member.
            principal_id: The member's principal ID to associate with the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_member_to_queue_error_mapper,
            request_options=request_options,
        )

    async def disassociate_member_from_farm(
        self, farm_id: str, principal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromFarmErrorBody]:
        """Disassociates a member from a farm.

        Args:
            farm_id: The farm ID of the farm to disassociate from the member.
            principal_id: A member's principal ID to disassociate from a farm.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/members/{principalId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("principalId", principal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_farm_error_mapper,
            request_options=request_options,
        )

    async def disassociate_member_from_fleet(
        self,
        farm_id: str,
        fleet_id: str,
        principal_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromFleetErrorBody]:
        """Disassociates a member from a fleet.

        Args:
            farm_id: The farm ID of the fleet to disassociate a member from.
            fleet_id: The fleet ID of the fleet to from which to disassociate a member.
            principal_id: A member's principal ID to disassociate from a fleet.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("fleetId", fleet_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_fleet_error_mapper,
            request_options=request_options,
        )

    async def disassociate_member_from_job(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        principal_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromJobErrorBody]:
        """Disassociates a member from a job.

        Args:
            farm_id: The farm ID for the job to disassociate from the member.
            queue_id: The queue ID connected to a job for which you're disassociating a member.
            job_id: The job ID to disassociate from a member in a job.
            principal_id: A member's principal ID to disassociate from a job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members/{principalId}"
            ),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("jobId", job_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_job_error_mapper,
            request_options=request_options,
        )

    async def disassociate_member_from_queue(
        self,
        farm_id: str,
        queue_id: str,
        principal_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateMemberFromQueueErrorBody]:
        """Disassociates a member from a queue.

        Args:
            farm_id: The farm ID for the queue to disassociate from a member.
            queue_id: The queue ID of the queue in which you're disassociating from a member.
            principal_id: A member's principal ID to disassociate from a queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/members/{principalId}"),
            path_params=[
                param[str]("farmId", farm_id),
                param[str]("queueId", queue_id),
                param[str]("principalId", principal_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_from_queue_error_mapper,
            request_options=request_options,
        )

    async def list_farm_members(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFarmMembersResponse, ListFarmMembersErrorBody]:
        """Lists the members of a farm.

        Args:
            farm_id: The farm ID.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/members"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFarmMembersResponse],
            error_mapper=list_farm_members_error_mapper,
            request_options=request_options,
        )

    async def list_fleet_members(
        self,
        farm_id: str,
        fleet_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFleetMembersResponse, ListFleetMembersErrorBody]:
        """Lists fleet members.

        Args:
            farm_id: The farm ID of the fleet.
            fleet_id: The fleet ID to include on the list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/fleets/{fleetId}/members"),
            path_params=[param[str]("farmId", farm_id), param[str]("fleetId", fleet_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFleetMembersResponse],
            error_mapper=list_fleet_members_error_mapper,
            request_options=request_options,
        )

    async def list_job_members(
        self,
        farm_id: str,
        queue_id: str,
        job_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobMembersResponse, ListJobMembersErrorBody]:
        """Lists members on a job.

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
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id), param[str]("jobId", job_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobMembersResponse],
            error_mapper=list_job_members_error_mapper,
            request_options=request_options,
        )

    async def list_queue_members(
        self,
        farm_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueMembersResponse, ListQueueMembersErrorBody]:
        """Lists the members in a queue.

        Args:
            farm_id: The farm ID for the queue.
            queue_id: The queue ID to include on the list.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/queues/{queueId}/members"),
            path_params=[param[str]("farmId", farm_id), param[str]("queueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueueMembersResponse],
            error_mapper=list_queue_members_error_mapper,
            request_options=request_options,
        )
