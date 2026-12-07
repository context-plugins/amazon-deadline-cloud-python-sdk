<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sessions — operations

Accessor: `client.sessions` · Source: `amazon_deadline_cloud/apis/sessions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sessions.get_session

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions/{sessionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_session(farm_id: str, queue_id: str, job_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `session_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `session_id` — path `sessionId`
- **Returns (parsed)**: `GetSessionResponse`
- **Returns (raw)**: `ApiResult[GetSessionResponse, GetSessionErrorBody]`
- **Error**: `GetSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionResponse` | `amazon_deadline_cloud/models/get_session_response.py` |
| `GetSessionErrorBody` | `amazon_deadline_cloud/errors/get_session_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.sessions.list_sessions

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions`
- **Auth**: `sigv4`
- **Signature**: `def list_sessions(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSessionsResponse`
- **Returns (raw)**: `ApiResult[ListSessionsResponse, ListSessionsErrorBody]`
- **Error**: `ListSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSessionsResponse` | `amazon_deadline_cloud/models/list_sessions_response.py` |
| `ListSessionsErrorBody` | `amazon_deadline_cloud/errors/list_sessions_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.sessions.list_sessions_for_worker

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/sessions`
- **Auth**: `sigv4`
- **Signature**: `def list_sessions_for_worker(farm_id: str, fleet_id: str, worker_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSessionsForWorkerResponse`
- **Returns (raw)**: `ApiResult[ListSessionsForWorkerResponse, ListSessionsForWorkerErrorBody]`
- **Error**: `ListSessionsForWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSessionsForWorkerResponse` | `amazon_deadline_cloud/models/list_sessions_for_worker_response.py` |
| `ListSessionsForWorkerErrorBody` | `amazon_deadline_cloud/errors/list_sessions_for_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.sessions.update_session

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/sessions/{sessionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_session(farm_id: str, queue_id: str, job_id: str, session_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobIdSessionsSessionId20231012Request | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `session_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `session_id` — path `sessionId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateSessionErrorBody]`
- **Error**: `UpdateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesJobsJobIdSessionsSessionId20231012Request` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_sessions_session_id20231012_request.py` |
| `FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_sessions_session_id20231012_request.py` |
| `UpdateSessionErrorBody` | `amazon_deadline_cloud/errors/update_session_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

