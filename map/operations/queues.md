<!-- Generated file — do not edit; regenerated with the SDK. -->

# Queues — operations

Accessor: `client.queues` · Source: `amazon_deadline_cloud/apis/queues.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queues.create_queue

- **Route**: `POST /2023-10-12/farms/{farmId}/queues`
- **Auth**: `sigv4`
- **Signature**: `def create_queue(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateQueueResponse`
- **Returns (raw)**: `ApiResult[CreateQueueResponse, CreateQueueErrorBody]`
- **Error**: `CreateQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueues20231012Request` | `amazon_deadline_cloud/models/farms_queues20231012_request.py` |
| `FarmsQueues20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues20231012_request.py` |
| `CreateQueueResponse` | `amazon_deadline_cloud/models/create_queue_response.py` |
| `CreateQueueErrorBody` | `amazon_deadline_cloud/errors/create_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queues.delete_queue

- **Route**: `DELETE /2023-10-12/farms/{farmId}/queues/{queueId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_queue(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteQueueErrorBody]`
- **Error**: `DeleteQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQueueErrorBody` | `amazon_deadline_cloud/errors/delete_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queues.get_queue

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}`
- **Auth**: `sigv4`
- **Signature**: `def get_queue(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId`
- **Returns (parsed)**: `GetQueueResponse`
- **Returns (raw)**: `ApiResult[GetQueueResponse, GetQueueErrorBody]`
- **Error**: `GetQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetQueueResponse` | `amazon_deadline_cloud/models/get_queue_response.py` |
| `GetQueueErrorBody` | `amazon_deadline_cloud/errors/get_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queues.list_queues

- **Route**: `GET /2023-10-12/farms/{farmId}/queues`
- **Auth**: `sigv4`
- **Signature**: `def list_queues(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, status: StatusListQueuesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `principal_id` — query `principalId` · `status` — query
- **Returns (parsed)**: `ListQueuesResponse`
- **Returns (raw)**: `ApiResult[ListQueuesResponse, ListQueuesErrorBody]`
- **Error**: `ListQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListQueuesOrStr` | `amazon_deadline_cloud/models/enums/status_list_queues.py` |
| `ListQueuesResponse` | `amazon_deadline_cloud/models/list_queues_response.py` |
| `ListQueuesErrorBody` | `amazon_deadline_cloud/errors/list_queues_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queues.update_queue

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queues/{queueId}`
- **Auth**: `sigv4`
- **Signature**: `def update_queue(farm_id: str, queue_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateQueueErrorBody]`
- **Error**: `UpdateQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueues20231012RequestUpdateQueue` | `amazon_deadline_cloud/models/farms_queues20231012_request_update_queue.py` |
| `FarmsQueues20231012RequestUpdateQueueDict` | `amazon_deadline_cloud/models/farms_queues20231012_request_update_queue.py` |
| `UpdateQueueErrorBody` | `amazon_deadline_cloud/errors/update_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

