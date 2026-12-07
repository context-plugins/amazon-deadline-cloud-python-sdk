<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workers — operations

Accessor: `client.workers` · Source: `amazon_deadline_cloud/apis/workers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workers.create_worker

- **Route**: `POST /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers`
- **Auth**: `sigv4`
- **Signature**: `def create_worker(farm_id: str, fleet_id: str, *, x_amz_client_token: str | None = None, body: FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateWorkerResponse`
- **Returns (raw)**: `ApiResult[CreateWorkerResponse, CreateWorkerErrorBody]`
- **Error**: `CreateWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleetsWorkers20231012Request` | `amazon_deadline_cloud/models/farms_fleets_workers20231012_request.py` |
| `FarmsFleetsWorkers20231012RequestDict` | `amazon_deadline_cloud/models/farms_fleets_workers20231012_request.py` |
| `CreateWorkerResponse` | `amazon_deadline_cloud/models/create_worker_response.py` |
| `CreateWorkerErrorBody` | `amazon_deadline_cloud/errors/create_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.workers.delete_worker

- **Route**: `DELETE /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_worker(farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWorkerErrorBody]`
- **Error**: `DeleteWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkerErrorBody` | `amazon_deadline_cloud/errors/delete_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.workers.get_worker

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}`
- **Auth**: `sigv4`
- **Signature**: `def get_worker(farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId`
- **Returns (parsed)**: `GetWorkerResponse`
- **Returns (raw)**: `ApiResult[GetWorkerResponse, GetWorkerErrorBody]`
- **Error**: `GetWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkerResponse` | `amazon_deadline_cloud/models/get_worker_response.py` |
| `GetWorkerErrorBody` | `amazon_deadline_cloud/errors/get_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.workers.list_workers

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers`
- **Auth**: `sigv4`
- **Signature**: `def list_workers(farm_id: str, fleet_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWorkersResponse`
- **Returns (raw)**: `ApiResult[ListWorkersResponse, ListWorkersErrorBody]`
- **Error**: `ListWorkersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkersResponse` | `amazon_deadline_cloud/models/list_workers_response.py` |
| `ListWorkersErrorBody` | `amazon_deadline_cloud/errors/list_workers_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.workers.update_worker

- **Route**: `PATCH /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}`
- **Auth**: `sigv4`
- **Signature**: `def update_worker(farm_id: str, fleet_id: str, worker_id: str, *, body: FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId` · `body` — JSON body
- **Returns (parsed)**: `UpdateWorkerResponse`
- **Returns (raw)**: `ApiResult[UpdateWorkerResponse, UpdateWorkerErrorBody]`
- **Error**: `UpdateWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleetsWorkersWorkerId20231012Request` | `amazon_deadline_cloud/models/farms_fleets_workers_worker_id20231012_request.py` |
| `FarmsFleetsWorkersWorkerId20231012RequestDict` | `amazon_deadline_cloud/models/farms_fleets_workers_worker_id20231012_request.py` |
| `UpdateWorkerResponse` | `amazon_deadline_cloud/models/update_worker_response.py` |
| `UpdateWorkerErrorBody` | `amazon_deadline_cloud/errors/update_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

