<!-- Generated file — do not edit; regenerated with the SDK. -->

# Search — operations

Accessor: `client.search` · Source: `amazon_deadline_cloud/apis/search.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.search.search_jobs

- **Route**: `POST /2023-10-12/farms/{farmId}/search/jobs`
- **Auth**: `sigv4`
- **Signature**: `def search_jobs(farm_id: str, *, body: FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `SearchJobsResponse`
- **Returns (raw)**: `ApiResult[SearchJobsResponse, SearchJobsErrorBody]`
- **Error**: `SearchJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsSearchJobs20231012Request` | `amazon_deadline_cloud/models/farms_search_jobs20231012_request.py` |
| `FarmsSearchJobs20231012RequestDict` | `amazon_deadline_cloud/models/farms_search_jobs20231012_request.py` |
| `SearchJobsResponse` | `amazon_deadline_cloud/models/search_jobs_response.py` |
| `SearchJobsErrorBody` | `amazon_deadline_cloud/errors/search_jobs_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.search.search_steps

- **Route**: `POST /2023-10-12/farms/{farmId}/search/steps`
- **Auth**: `sigv4`
- **Signature**: `def search_steps(farm_id: str, *, body: FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `SearchStepsResponse`
- **Returns (raw)**: `ApiResult[SearchStepsResponse, SearchStepsErrorBody]`
- **Error**: `SearchStepsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsSearchSteps20231012Request` | `amazon_deadline_cloud/models/farms_search_steps20231012_request.py` |
| `FarmsSearchSteps20231012RequestDict` | `amazon_deadline_cloud/models/farms_search_steps20231012_request.py` |
| `SearchStepsResponse` | `amazon_deadline_cloud/models/search_steps_response.py` |
| `SearchStepsErrorBody` | `amazon_deadline_cloud/errors/search_steps_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.search.search_tasks

- **Route**: `POST /2023-10-12/farms/{farmId}/search/tasks`
- **Auth**: `sigv4`
- **Signature**: `def search_tasks(farm_id: str, *, body: FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `SearchTasksResponse`
- **Returns (raw)**: `ApiResult[SearchTasksResponse, SearchTasksErrorBody]`
- **Error**: `SearchTasksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsSearchTasks20231012Request` | `amazon_deadline_cloud/models/farms_search_tasks20231012_request.py` |
| `FarmsSearchTasks20231012RequestDict` | `amazon_deadline_cloud/models/farms_search_tasks20231012_request.py` |
| `SearchTasksResponse` | `amazon_deadline_cloud/models/search_tasks_response.py` |
| `SearchTasksErrorBody` | `amazon_deadline_cloud/errors/search_tasks_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.search.search_workers

- **Route**: `POST /2023-10-12/farms/{farmId}/search/workers`
- **Auth**: `sigv4`
- **Signature**: `def search_workers(farm_id: str, *, body: FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `SearchWorkersResponse`
- **Returns (raw)**: `ApiResult[SearchWorkersResponse, SearchWorkersErrorBody]`
- **Error**: `SearchWorkersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsSearchWorkers20231012Request` | `amazon_deadline_cloud/models/farms_search_workers20231012_request.py` |
| `FarmsSearchWorkers20231012RequestDict` | `amazon_deadline_cloud/models/farms_search_workers20231012_request.py` |
| `SearchWorkersResponse` | `amazon_deadline_cloud/models/search_workers_response.py` |
| `SearchWorkersErrorBody` | `amazon_deadline_cloud/errors/search_workers_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

