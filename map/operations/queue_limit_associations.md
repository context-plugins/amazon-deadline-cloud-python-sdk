<!-- Generated file — do not edit; regenerated with the SDK. -->

# QueueLimitAssociations — operations

Accessor: `client.queue_limit_associations` · Source: `amazon_deadline_cloud/apis/queue_limit_associations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queue_limit_associations.create_queue_limit_association

- **Route**: `PUT /2023-10-12/farms/{farmId}/queue-limit-associations`
- **Auth**: `sigv4`
- **Signature**: `def create_queue_limit_association(farm_id: str, *, body: FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateQueueLimitAssociationErrorBody]`
- **Error**: `CreateQueueLimitAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueueLimitAssociations20231012Request` | `amazon_deadline_cloud/models/farms_queue_limit_associations20231012_request.py` |
| `FarmsQueueLimitAssociations20231012RequestDict` | `amazon_deadline_cloud/models/farms_queue_limit_associations20231012_request.py` |
| `CreateQueueLimitAssociationErrorBody` | `amazon_deadline_cloud/errors/create_queue_limit_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_limit_associations.delete_queue_limit_association

- **Route**: `DELETE /2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_queue_limit_association(farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `limit_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `limit_id` — path `limitId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteQueueLimitAssociationErrorBody]`
- **Error**: `DeleteQueueLimitAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQueueLimitAssociationErrorBody` | `amazon_deadline_cloud/errors/delete_queue_limit_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_limit_associations.get_queue_limit_association

- **Route**: `GET /2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}`
- **Auth**: `sigv4`
- **Signature**: `def get_queue_limit_association(farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `limit_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `limit_id` — path `limitId`
- **Returns (parsed)**: `GetQueueLimitAssociationResponse`
- **Returns (raw)**: `ApiResult[GetQueueLimitAssociationResponse, GetQueueLimitAssociationErrorBody]`
- **Error**: `GetQueueLimitAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetQueueLimitAssociationResponse` | `amazon_deadline_cloud/models/get_queue_limit_association_response.py` |
| `GetQueueLimitAssociationErrorBody` | `amazon_deadline_cloud/errors/get_queue_limit_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_limit_associations.list_queue_limit_associations

- **Route**: `GET /2023-10-12/farms/{farmId}/queue-limit-associations`
- **Auth**: `sigv4`
- **Signature**: `def list_queue_limit_associations(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, queue_id: str | None = None, limit_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `queue_id` — query `queueId` · `limit_id` — query `limitId`
- **Returns (parsed)**: `ListQueueLimitAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListQueueLimitAssociationsResponse, ListQueueLimitAssociationsErrorBody]`
- **Error**: `ListQueueLimitAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListQueueLimitAssociationsResponse` | `amazon_deadline_cloud/models/list_queue_limit_associations_response.py` |
| `ListQueueLimitAssociationsErrorBody` | `amazon_deadline_cloud/errors/list_queue_limit_associations_error.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_limit_associations.update_queue_limit_association

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queue-limit-associations/{queueId}/{limitId}`
- **Auth**: `sigv4`
- **Signature**: `def update_queue_limit_association(farm_id: str, queue_id: str, limit_id: str, *, body: FarmsQueueLimitAssociationsLimitId20231012Request | FarmsQueueLimitAssociationsLimitId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `limit_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `limit_id` — path `limitId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateQueueLimitAssociationErrorBody]`
- **Error**: `UpdateQueueLimitAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueueLimitAssociationsLimitId20231012Request` | `amazon_deadline_cloud/models/farms_queue_limit_associations_limit_id20231012_request.py` |
| `FarmsQueueLimitAssociationsLimitId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queue_limit_associations_limit_id20231012_request.py` |
| `UpdateQueueLimitAssociationErrorBody` | `amazon_deadline_cloud/errors/update_queue_limit_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

