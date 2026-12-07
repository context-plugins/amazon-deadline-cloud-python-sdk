<!-- Generated file — do not edit; regenerated with the SDK. -->

# Environments — operations

Accessor: `client.environments` · Source: `amazon_deadline_cloud/apis/environments.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environments.create_queue_environment

- **Route**: `POST /2023-10-12/farms/{farmId}/queues/{queueId}/environments`
- **Auth**: `sigv4`
- **Signature**: `def create_queue_environment(farm_id: str, queue_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateQueueEnvironmentResponse`
- **Returns (raw)**: `ApiResult[CreateQueueEnvironmentResponse, CreateQueueEnvironmentErrorBody]`
- **Error**: `CreateQueueEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesEnvironments20231012Request` | `amazon_deadline_cloud/models/farms_queues_environments20231012_request.py` |
| `FarmsQueuesEnvironments20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_environments20231012_request.py` |
| `CreateQueueEnvironmentResponse` | `amazon_deadline_cloud/models/create_queue_environment_response.py` |
| `CreateQueueEnvironmentErrorBody` | `amazon_deadline_cloud/errors/create_queue_environment_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_deadline_cloud/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.environments.delete_queue_environment

- **Route**: `DELETE /2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_queue_environment(farm_id: str, queue_id: str, queue_environment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `queue_environment_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `queue_environment_id` — path `queueEnvironmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteQueueEnvironmentErrorBody]`
- **Error**: `DeleteQueueEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQueueEnvironmentErrorBody` | `amazon_deadline_cloud/errors/delete_queue_environment_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.environments.get_queue_environment

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_queue_environment(farm_id: str, queue_id: str, queue_environment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `queue_environment_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `queue_environment_id` — path `queueEnvironmentId`
- **Returns (parsed)**: `GetQueueEnvironmentResponse`
- **Returns (raw)**: `ApiResult[GetQueueEnvironmentResponse, GetQueueEnvironmentErrorBody]`
- **Error**: `GetQueueEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetQueueEnvironmentResponse` | `amazon_deadline_cloud/models/get_queue_environment_response.py` |
| `GetQueueEnvironmentErrorBody` | `amazon_deadline_cloud/errors/get_queue_environment_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.environments.list_queue_environments

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/environments`
- **Auth**: `sigv4`
- **Signature**: `def list_queue_environments(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListQueueEnvironmentsResponse`
- **Returns (raw)**: `ApiResult[ListQueueEnvironmentsResponse, ListQueueEnvironmentsErrorBody]`
- **Error**: `ListQueueEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListQueueEnvironmentsResponse` | `amazon_deadline_cloud/models/list_queue_environments_response.py` |
| `ListQueueEnvironmentsErrorBody` | `amazon_deadline_cloud/errors/list_queue_environments_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.environments.update_queue_environment

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queues/{queueId}/environments/{queueEnvironmentId}`
- **Auth**: `sigv4`
- **Signature**: `def update_queue_environment(farm_id: str, queue_id: str, queue_environment_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `queue_environment_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `queue_environment_id` — path `queueEnvironmentId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateQueueEnvironmentErrorBody]`
- **Error**: `UpdateQueueEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request` | `amazon_deadline_cloud/models/farms_queues_environments_queue_environment_id20231012_request.py` |
| `FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_environments_queue_environment_id20231012_request.py` |
| `UpdateQueueEnvironmentErrorBody` | `amazon_deadline_cloud/errors/update_queue_environment_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

