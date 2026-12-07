<!-- Generated file — do not edit; regenerated with the SDK. -->

# Members — operations

Accessor: `client.members` · Source: `amazon_deadline_cloud/apis/members.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.members.associate_member_to_farm

- **Route**: `PUT /2023-10-12/farms/{farmId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def associate_member_to_farm(farm_id: str, principal_id: str, *, body: FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `principal_id` — path `principalId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateMemberToFarmErrorBody]`
- **Error**: `AssociateMemberToFarmErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsMembers20231012Request` | `amazon_deadline_cloud/models/farms_members20231012_request.py` |
| `FarmsMembers20231012RequestDict` | `amazon_deadline_cloud/models/farms_members20231012_request.py` |
| `AssociateMemberToFarmErrorBody` | `amazon_deadline_cloud/errors/associate_member_to_farm_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.associate_member_to_fleet

- **Route**: `PUT /2023-10-12/farms/{farmId}/fleets/{fleetId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def associate_member_to_fleet(farm_id: str, fleet_id: str, principal_id: str, *, body: FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `principal_id` — path `principalId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateMemberToFleetErrorBody]`
- **Error**: `AssociateMemberToFleetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleetsMembersPrincipalId20231012Request` | `amazon_deadline_cloud/models/farms_fleets_members_principal_id20231012_request.py` |
| `FarmsFleetsMembersPrincipalId20231012RequestDict` | `amazon_deadline_cloud/models/farms_fleets_members_principal_id20231012_request.py` |
| `AssociateMemberToFleetErrorBody` | `amazon_deadline_cloud/errors/associate_member_to_fleet_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.associate_member_to_job

- **Route**: `PUT /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def associate_member_to_job(farm_id: str, queue_id: str, job_id: str, principal_id: str, *, body: FarmsQueuesJobsJobIdMembersPrincipalId20231012Request | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `principal_id` — path `principalId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateMemberToJobErrorBody]`
- **Error**: `AssociateMemberToJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesJobsJobIdMembersPrincipalId20231012Request` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_members_principal_id20231012_request.py` |
| `FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_members_principal_id20231012_request.py` |
| `AssociateMemberToJobErrorBody` | `amazon_deadline_cloud/errors/associate_member_to_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.associate_member_to_queue

- **Route**: `PUT /2023-10-12/farms/{farmId}/queues/{queueId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def associate_member_to_queue(farm_id: str, queue_id: str, principal_id: str, *, body: FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `principal_id` — path `principalId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateMemberToQueueErrorBody]`
- **Error**: `AssociateMemberToQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesMembersPrincipalId20231012Request` | `amazon_deadline_cloud/models/farms_queues_members_principal_id20231012_request.py` |
| `FarmsQueuesMembersPrincipalId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_members_principal_id20231012_request.py` |
| `AssociateMemberToQueueErrorBody` | `amazon_deadline_cloud/errors/associate_member_to_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.disassociate_member_from_farm

- **Route**: `DELETE /2023-10-12/farms/{farmId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_member_from_farm(farm_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `principal_id` — path `principalId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateMemberFromFarmErrorBody]`
- **Error**: `DisassociateMemberFromFarmErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateMemberFromFarmErrorBody` | `amazon_deadline_cloud/errors/disassociate_member_from_farm_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.disassociate_member_from_fleet

- **Route**: `DELETE /2023-10-12/farms/{farmId}/fleets/{fleetId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_member_from_fleet(farm_id: str, fleet_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `principal_id` — path `principalId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateMemberFromFleetErrorBody]`
- **Error**: `DisassociateMemberFromFleetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateMemberFromFleetErrorBody` | `amazon_deadline_cloud/errors/disassociate_member_from_fleet_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.disassociate_member_from_job

- **Route**: `DELETE /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_member_from_job(farm_id: str, queue_id: str, job_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `principal_id` — path `principalId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateMemberFromJobErrorBody]`
- **Error**: `DisassociateMemberFromJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateMemberFromJobErrorBody` | `amazon_deadline_cloud/errors/disassociate_member_from_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.disassociate_member_from_queue

- **Route**: `DELETE /2023-10-12/farms/{farmId}/queues/{queueId}/members/{principalId}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_member_from_queue(farm_id: str, queue_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `principal_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `principal_id` — path `principalId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateMemberFromQueueErrorBody]`
- **Error**: `DisassociateMemberFromQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateMemberFromQueueErrorBody` | `amazon_deadline_cloud/errors/disassociate_member_from_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.list_farm_members

- **Route**: `GET /2023-10-12/farms/{farmId}/members`
- **Auth**: `sigv4`
- **Signature**: `def list_farm_members(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListFarmMembersResponse`
- **Returns (raw)**: `ApiResult[ListFarmMembersResponse, ListFarmMembersErrorBody]`
- **Error**: `ListFarmMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFarmMembersResponse` | `amazon_deadline_cloud/models/list_farm_members_response.py` |
| `ListFarmMembersErrorBody` | `amazon_deadline_cloud/errors/list_farm_members_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.list_fleet_members

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/members`
- **Auth**: `sigv4`
- **Signature**: `def list_fleet_members(farm_id: str, fleet_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListFleetMembersResponse`
- **Returns (raw)**: `ApiResult[ListFleetMembersResponse, ListFleetMembersErrorBody]`
- **Error**: `ListFleetMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFleetMembersResponse` | `amazon_deadline_cloud/models/list_fleet_members_response.py` |
| `ListFleetMembersErrorBody` | `amazon_deadline_cloud/errors/list_fleet_members_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.list_job_members

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/members`
- **Auth**: `sigv4`
- **Signature**: `def list_job_members(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListJobMembersResponse`
- **Returns (raw)**: `ApiResult[ListJobMembersResponse, ListJobMembersErrorBody]`
- **Error**: `ListJobMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobMembersResponse` | `amazon_deadline_cloud/models/list_job_members_response.py` |
| `ListJobMembersErrorBody` | `amazon_deadline_cloud/errors/list_job_members_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.members.list_queue_members

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/members`
- **Auth**: `sigv4`
- **Signature**: `def list_queue_members(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListQueueMembersResponse`
- **Returns (raw)**: `ApiResult[ListQueueMembersResponse, ListQueueMembersErrorBody]`
- **Error**: `ListQueueMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListQueueMembersResponse` | `amazon_deadline_cloud/models/list_queue_members_response.py` |
| `ListQueueMembersErrorBody` | `amazon_deadline_cloud/errors/list_queue_members_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

