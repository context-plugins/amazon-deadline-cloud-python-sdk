<!-- Generated file — do not edit; regenerated with the SDK. -->

# QueueFleetAssociations — operations

Accessor: `client.queue_fleet_associations` · Source: `amazon_deadline_cloud/apis/queue_fleet_associations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queue_fleet_associations.create_queue_fleet_association

- **Route**: `PUT /2023-10-12/farms/{farmId}/queue-fleet-associations`
- **Auth**: `sigv4`
- **Signature**: `def create_queue_fleet_association(farm_id: str, *, body: FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateQueueFleetAssociationErrorBody]`
- **Error**: `CreateQueueFleetAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueueFleetAssociations20231012Request` | `amazon_deadline_cloud/models/farms_queue_fleet_associations20231012_request.py` |
| `FarmsQueueFleetAssociations20231012RequestDict` | `amazon_deadline_cloud/models/farms_queue_fleet_associations20231012_request.py` |
| `CreateQueueFleetAssociationErrorBody` | `amazon_deadline_cloud/errors/create_queue_fleet_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_fleet_associations.delete_queue_fleet_association

- **Route**: `DELETE /2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_queue_fleet_association(farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `fleet_id` — path `fleetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteQueueFleetAssociationErrorBody]`
- **Error**: `DeleteQueueFleetAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQueueFleetAssociationErrorBody` | `amazon_deadline_cloud/errors/delete_queue_fleet_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_fleet_associations.get_queue_fleet_association

- **Route**: `GET /2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_queue_fleet_association(farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `fleet_id` — path `fleetId`
- **Returns (parsed)**: `GetQueueFleetAssociationResponse`
- **Returns (raw)**: `ApiResult[GetQueueFleetAssociationResponse, GetQueueFleetAssociationErrorBody]`
- **Error**: `GetQueueFleetAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetQueueFleetAssociationResponse` | `amazon_deadline_cloud/models/get_queue_fleet_association_response.py` |
| `GetQueueFleetAssociationErrorBody` | `amazon_deadline_cloud/errors/get_queue_fleet_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_fleet_associations.list_queue_fleet_associations

- **Route**: `GET /2023-10-12/farms/{farmId}/queue-fleet-associations`
- **Auth**: `sigv4`
- **Signature**: `def list_queue_fleet_associations(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, queue_id: str | None = None, fleet_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `queue_id` — query `queueId` · `fleet_id` — query `fleetId`
- **Returns (parsed)**: `ListQueueFleetAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListQueueFleetAssociationsResponse, ListQueueFleetAssociationsErrorBody]`
- **Error**: `ListQueueFleetAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListQueueFleetAssociationsResponse` | `amazon_deadline_cloud/models/list_queue_fleet_associations_response.py` |
| `ListQueueFleetAssociationsErrorBody` | `amazon_deadline_cloud/errors/list_queue_fleet_associations_error.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.queue_fleet_associations.update_queue_fleet_association

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queue-fleet-associations/{queueId}/{fleetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_queue_fleet_association(farm_id: str, queue_id: str, fleet_id: str, *, body: FarmsQueueFleetAssociationsFleetId20231012Request | FarmsQueueFleetAssociationsFleetId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `fleet_id` — path `fleetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateQueueFleetAssociationErrorBody]`
- **Error**: `UpdateQueueFleetAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueueFleetAssociationsFleetId20231012Request` | `amazon_deadline_cloud/models/farms_queue_fleet_associations_fleet_id20231012_request.py` |
| `FarmsQueueFleetAssociationsFleetId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queue_fleet_associations_fleet_id20231012_request.py` |
| `UpdateQueueFleetAssociationErrorBody` | `amazon_deadline_cloud/errors/update_queue_fleet_association_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

