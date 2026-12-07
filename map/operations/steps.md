<!-- Generated file — do not edit; regenerated with the SDK. -->

# Steps — operations

Accessor: `client.steps` · Source: `amazon_deadline_cloud/apis/steps.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.steps.get_step

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}`
- **Auth**: `sigv4`
- **Signature**: `def get_step(farm_id: str, queue_id: str, job_id: str, step_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `step_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `step_id` — path `stepId`
- **Returns (parsed)**: `GetStepResponse`
- **Returns (raw)**: `ApiResult[GetStepResponse, GetStepErrorBody]`
- **Error**: `GetStepErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStepResponse` | `amazon_deadline_cloud/models/get_step_response.py` |
| `GetStepErrorBody` | `amazon_deadline_cloud/errors/get_step_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.steps.list_steps

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps`
- **Auth**: `sigv4`
- **Signature**: `def list_steps(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListStepsResponse`
- **Returns (raw)**: `ApiResult[ListStepsResponse, ListStepsErrorBody]`
- **Error**: `ListStepsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStepsResponse` | `amazon_deadline_cloud/models/list_steps_response.py` |
| `ListStepsErrorBody` | `amazon_deadline_cloud/errors/list_steps_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.steps.update_step

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}`
- **Auth**: `sigv4`
- **Signature**: `def update_step(farm_id: str, queue_id: str, job_id: str, step_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobIdStepsStepId20231012Request | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `step_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `step_id` — path `stepId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateStepErrorBody]`
- **Error**: `UpdateStepErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesJobsJobIdStepsStepId20231012Request` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_steps_step_id20231012_request.py` |
| `FarmsQueuesJobsJobIdStepsStepId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_steps_step_id20231012_request.py` |
| `UpdateStepErrorBody` | `amazon_deadline_cloud/errors/update_step_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

