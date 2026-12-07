<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_deadline_cloud/apis/jobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.create_job

- **Route**: `POST /2023-10-12/farms/{farmId}/queues/{queueId}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def create_job(farm_id: str, queue_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateJobResponse`
- **Returns (raw)**: `ApiResult[CreateJobResponse, CreateJobErrorBody]`
- **Error**: `CreateJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesJobs20231012Request` | `amazon_deadline_cloud/models/farms_queues_jobs20231012_request.py` |
| `FarmsQueuesJobs20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_jobs20231012_request.py` |
| `CreateJobResponse` | `amazon_deadline_cloud/models/create_job_response.py` |
| `CreateJobErrorBody` | `amazon_deadline_cloud/errors/create_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.jobs.get_job

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_job(farm_id: str, queue_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId`
- **Returns (parsed)**: `GetJobResponse`
- **Returns (raw)**: `ApiResult[GetJobResponse, GetJobErrorBody]`
- **Error**: `GetJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobResponse` | `amazon_deadline_cloud/models/get_job_response.py` |
| `GetJobErrorBody` | `amazon_deadline_cloud/errors/get_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.jobs.list_jobs

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_jobs(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `principal_id` — query `principalId`
- **Returns (parsed)**: `ListJobsResponse`
- **Returns (raw)**: `ApiResult[ListJobsResponse, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobsResponse` | `amazon_deadline_cloud/models/list_jobs_response.py` |
| `ListJobsErrorBody` | `amazon_deadline_cloud/errors/list_jobs_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.jobs.update_job

- **Route**: `PATCH /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def update_job(farm_id: str, queue_id: str, job_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateJobErrorBody]`
- **Error**: `UpdateJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesJobsJobId20231012Request` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id20231012_request.py` |
| `FarmsQueuesJobsJobId20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id20231012_request.py` |
| `UpdateJobErrorBody` | `amazon_deadline_cloud/errors/update_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

