<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_deadline_cloud/apis/operations.py` · 26 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.assume_fleet_role_for_read

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/read-roles`
- **Auth**: `sigv4`
- **Signature**: `def assume_fleet_role_for_read(farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId`
- **Returns (parsed)**: `AssumeFleetRoleForReadResponse`
- **Returns (raw)**: `ApiResult[AssumeFleetRoleForReadResponse, AssumeFleetRoleForReadErrorBody]`
- **Error**: `AssumeFleetRoleForReadErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssumeFleetRoleForReadResponse` | `amazon_deadline_cloud/models/assume_fleet_role_for_read_response.py` |
| `AssumeFleetRoleForReadErrorBody` | `amazon_deadline_cloud/errors/assume_fleet_role_for_read_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.assume_fleet_role_for_worker

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/fleet-roles`
- **Auth**: `sigv4`
- **Signature**: `def assume_fleet_role_for_worker(farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId`
- **Returns (parsed)**: `AssumeFleetRoleForWorkerResponse`
- **Returns (raw)**: `ApiResult[AssumeFleetRoleForWorkerResponse, AssumeFleetRoleForWorkerErrorBody]`
- **Error**: `AssumeFleetRoleForWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssumeFleetRoleForWorkerResponse` | `amazon_deadline_cloud/models/assume_fleet_role_for_worker_response.py` |
| `AssumeFleetRoleForWorkerErrorBody` | `amazon_deadline_cloud/errors/assume_fleet_role_for_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.assume_queue_role_for_read

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/read-roles`
- **Auth**: `sigv4`
- **Signature**: `def assume_queue_role_for_read(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId`
- **Returns (parsed)**: `AssumeQueueRoleForReadResponse`
- **Returns (raw)**: `ApiResult[AssumeQueueRoleForReadResponse, AssumeQueueRoleForReadErrorBody]`
- **Error**: `AssumeQueueRoleForReadErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssumeQueueRoleForReadResponse` | `amazon_deadline_cloud/models/assume_queue_role_for_read_response.py` |
| `AssumeQueueRoleForReadErrorBody` | `amazon_deadline_cloud/errors/assume_queue_role_for_read_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.assume_queue_role_for_user

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/user-roles`
- **Auth**: `sigv4`
- **Signature**: `def assume_queue_role_for_user(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId`
- **Returns (parsed)**: `AssumeQueueRoleForUserResponse`
- **Returns (raw)**: `ApiResult[AssumeQueueRoleForUserResponse, AssumeQueueRoleForUserErrorBody]`
- **Error**: `AssumeQueueRoleForUserErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssumeQueueRoleForUserResponse` | `amazon_deadline_cloud/models/assume_queue_role_for_user_response.py` |
| `AssumeQueueRoleForUserErrorBody` | `amazon_deadline_cloud/errors/assume_queue_role_for_user_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.assume_queue_role_for_worker

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/queue-roles`
- **Auth**: `sigv4`
- **Signature**: `def assume_queue_role_for_worker(farm_id: str, fleet_id: str, worker_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId` · `queue_id` — query `queueId`
- **Returns (parsed)**: `AssumeQueueRoleForWorkerResponse`
- **Returns (raw)**: `ApiResult[AssumeQueueRoleForWorkerResponse, AssumeQueueRoleForWorkerErrorBody]`
- **Error**: `AssumeQueueRoleForWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssumeQueueRoleForWorkerResponse` | `amazon_deadline_cloud/models/assume_queue_role_for_worker_response.py` |
| `AssumeQueueRoleForWorkerErrorBody` | `amazon_deadline_cloud/errors/assume_queue_role_for_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_job

- **Route**: `POST /2023-10-12/batch-get-job`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_job(*, body: BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetJobResponse`
- **Returns (raw)**: `ApiResult[BatchGetJobResponse, BatchGetJobErrorBody]`
- **Error**: `BatchGetJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetJob20231012Request` | `amazon_deadline_cloud/models/batch_get_job20231012_request.py` |
| `BatchGetJob20231012RequestDict` | `amazon_deadline_cloud/models/batch_get_job20231012_request.py` |
| `BatchGetJobResponse` | `amazon_deadline_cloud/models/batch_get_job_response.py` |
| `BatchGetJobErrorBody` | `amazon_deadline_cloud/errors/batch_get_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_job_entity

- **Route**: `POST /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/batchGetJobEntity`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_job_entity(farm_id: str, fleet_id: str, worker_id: str, *, body: FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId` · `body` — JSON body
- **Returns (parsed)**: `BatchGetJobEntityResponse`
- **Returns (raw)**: `ApiResult[BatchGetJobEntityResponse, BatchGetJobEntityErrorBody]`
- **Error**: `BatchGetJobEntityErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request` | `amazon_deadline_cloud/models/farms_fleets_workers_worker_id_batch_get_job_entity20231012_request.py` |
| `FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict` | `amazon_deadline_cloud/models/farms_fleets_workers_worker_id_batch_get_job_entity20231012_request.py` |
| `BatchGetJobEntityResponse` | `amazon_deadline_cloud/models/batch_get_job_entity_response.py` |
| `BatchGetJobEntityErrorBody` | `amazon_deadline_cloud/errors/batch_get_job_entity_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_session

- **Route**: `POST /2023-10-12/batch-get-session`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_session(*, body: BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetSessionResponse`
- **Returns (raw)**: `ApiResult[BatchGetSessionResponse, BatchGetSessionErrorBody]`
- **Error**: `BatchGetSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetSession20231012Request` | `amazon_deadline_cloud/models/batch_get_session20231012_request.py` |
| `BatchGetSession20231012RequestDict` | `amazon_deadline_cloud/models/batch_get_session20231012_request.py` |
| `BatchGetSessionResponse` | `amazon_deadline_cloud/models/batch_get_session_response.py` |
| `BatchGetSessionErrorBody` | `amazon_deadline_cloud/errors/batch_get_session_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_session_action

- **Route**: `POST /2023-10-12/batch-get-session-action`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_session_action(*, body: BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetSessionActionResponse`
- **Returns (raw)**: `ApiResult[BatchGetSessionActionResponse, BatchGetSessionActionErrorBody]`
- **Error**: `BatchGetSessionActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetSessionAction20231012Request` | `amazon_deadline_cloud/models/batch_get_session_action20231012_request.py` |
| `BatchGetSessionAction20231012RequestDict` | `amazon_deadline_cloud/models/batch_get_session_action20231012_request.py` |
| `BatchGetSessionActionResponse` | `amazon_deadline_cloud/models/batch_get_session_action_response.py` |
| `BatchGetSessionActionErrorBody` | `amazon_deadline_cloud/errors/batch_get_session_action_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_step

- **Route**: `POST /2023-10-12/batch-get-step`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_step(*, body: BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetStepResponse`
- **Returns (raw)**: `ApiResult[BatchGetStepResponse, BatchGetStepErrorBody]`
- **Error**: `BatchGetStepErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetStep20231012Request` | `amazon_deadline_cloud/models/batch_get_step20231012_request.py` |
| `BatchGetStep20231012RequestDict` | `amazon_deadline_cloud/models/batch_get_step20231012_request.py` |
| `BatchGetStepResponse` | `amazon_deadline_cloud/models/batch_get_step_response.py` |
| `BatchGetStepErrorBody` | `amazon_deadline_cloud/errors/batch_get_step_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_task

- **Route**: `POST /2023-10-12/batch-get-task`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_task(*, body: BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetTaskResponse`
- **Returns (raw)**: `ApiResult[BatchGetTaskResponse, BatchGetTaskErrorBody]`
- **Error**: `BatchGetTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetTask20231012Request` | `amazon_deadline_cloud/models/batch_get_task20231012_request.py` |
| `BatchGetTask20231012RequestDict` | `amazon_deadline_cloud/models/batch_get_task20231012_request.py` |
| `BatchGetTaskResponse` | `amazon_deadline_cloud/models/batch_get_task_response.py` |
| `BatchGetTaskErrorBody` | `amazon_deadline_cloud/errors/batch_get_task_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_get_worker

- **Route**: `POST /2023-10-12/batch-get-worker`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_worker(*, body: BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetWorkerResponse`
- **Returns (raw)**: `ApiResult[BatchGetWorkerResponse, BatchGetWorkerErrorBody]`
- **Error**: `BatchGetWorkerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetWorker20231012Request` | `amazon_deadline_cloud/models/batch_get_worker20231012_request.py` |
| `BatchGetWorker20231012RequestDict` | `amazon_deadline_cloud/models/batch_get_worker20231012_request.py` |
| `BatchGetWorkerResponse` | `amazon_deadline_cloud/models/batch_get_worker_response.py` |
| `BatchGetWorkerErrorBody` | `amazon_deadline_cloud/errors/batch_get_worker_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_update_job

- **Route**: `PATCH /2023-10-12/batch-update-job`
- **Auth**: `sigv4`
- **Signature**: `def batch_update_job(*, x_amz_client_token: str | None = None, body: BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `BatchUpdateJobResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateJobResponse, BatchUpdateJobErrorBody]`
- **Error**: `BatchUpdateJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchUpdateJob20231012Request` | `amazon_deadline_cloud/models/batch_update_job20231012_request.py` |
| `BatchUpdateJob20231012RequestDict` | `amazon_deadline_cloud/models/batch_update_job20231012_request.py` |
| `BatchUpdateJobResponse` | `amazon_deadline_cloud/models/batch_update_job_response.py` |
| `BatchUpdateJobErrorBody` | `amazon_deadline_cloud/errors/batch_update_job_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.batch_update_task

- **Route**: `PATCH /2023-10-12/batch-update-task`
- **Auth**: `sigv4`
- **Signature**: `def batch_update_task(*, x_amz_client_token: str | None = None, body: BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `BatchUpdateTaskResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateTaskResponse, BatchUpdateTaskErrorBody]`
- **Error**: `BatchUpdateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchUpdateTask20231012Request` | `amazon_deadline_cloud/models/batch_update_task20231012_request.py` |
| `BatchUpdateTask20231012RequestDict` | `amazon_deadline_cloud/models/batch_update_task20231012_request.py` |
| `BatchUpdateTaskResponse` | `amazon_deadline_cloud/models/batch_update_task_response.py` |
| `BatchUpdateTaskErrorBody` | `amazon_deadline_cloud/errors/batch_update_task_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.copy_job_template

- **Route**: `POST /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/template`
- **Auth**: `sigv4`
- **Signature**: `def copy_job_template(farm_id: str, queue_id: str, job_id: str, *, body: FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `body` — JSON body
- **Returns (parsed)**: `CopyJobTemplateResponse`
- **Returns (raw)**: `ApiResult[CopyJobTemplateResponse, CopyJobTemplateErrorBody]`
- **Error**: `CopyJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsQueuesJobsJobIdTemplate20231012Request` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_template20231012_request.py` |
| `FarmsQueuesJobsJobIdTemplate20231012RequestDict` | `amazon_deadline_cloud/models/farms_queues_jobs_job_id_template20231012_request.py` |
| `CopyJobTemplateResponse` | `amazon_deadline_cloud/models/copy_job_template_response.py` |
| `CopyJobTemplateErrorBody` | `amazon_deadline_cloud/errors/copy_job_template_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.get_monitor_settings

- **Route**: `GET /2023-10-12/monitors/{monitorId}/settings`
- **Auth**: `sigv4`
- **Signature**: `def get_monitor_settings(monitor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_id`
- **Params**: `monitor_id` — path `monitorId`
- **Returns (parsed)**: `GetMonitorSettingsResponse`
- **Returns (raw)**: `ApiResult[GetMonitorSettingsResponse, GetMonitorSettingsErrorBody]`
- **Error**: `GetMonitorSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMonitorSettingsResponse` | `amazon_deadline_cloud/models/get_monitor_settings_response.py` |
| `GetMonitorSettingsErrorBody` | `amazon_deadline_cloud/errors/get_monitor_settings_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.get_session_action

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/session-actions/{sessionActionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_session_action(farm_id: str, queue_id: str, job_id: str, session_action_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `session_action_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `session_action_id` — path `sessionActionId`
- **Returns (parsed)**: `GetSessionActionResponse`
- **Returns (raw)**: `ApiResult[GetSessionActionResponse, GetSessionActionErrorBody]`
- **Error**: `GetSessionActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionActionResponse` | `amazon_deadline_cloud/models/get_session_action_response.py` |
| `GetSessionActionErrorBody` | `amazon_deadline_cloud/errors/get_session_action_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.get_sessions_statistics_aggregation

- **Route**: `GET /2023-10-12/farms/{farmId}/sessions-statistics-aggregation`
- **Auth**: `sigv4`
- **Signature**: `def get_sessions_statistics_aggregation(farm_id: str, aggregation_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `aggregation_id`
- **Params**: `farm_id` — path `farmId` · `aggregation_id` — query `aggregationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetSessionsStatisticsAggregationResponse`
- **Returns (raw)**: `ApiResult[GetSessionsStatisticsAggregationResponse, GetSessionsStatisticsAggregationErrorBody]`
- **Error**: `GetSessionsStatisticsAggregationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionsStatisticsAggregationResponse` | `amazon_deadline_cloud/models/get_sessions_statistics_aggregation_response.py` |
| `GetSessionsStatisticsAggregationErrorBody` | `amazon_deadline_cloud/errors/get_sessions_statistics_aggregation_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.list_job_parameter_definitions

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/parameter-definitions`
- **Auth**: `sigv4`
- **Signature**: `def list_job_parameter_definitions(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListJobParameterDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListJobParameterDefinitionsResponse, ListJobParameterDefinitionsErrorBody]`
- **Error**: `ListJobParameterDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobParameterDefinitionsResponse` | `amazon_deadline_cloud/models/list_job_parameter_definitions_response.py` |
| `ListJobParameterDefinitionsErrorBody` | `amazon_deadline_cloud/errors/list_job_parameter_definitions_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.list_memberships

- **Route**: `GET /2023-10-12/memberships`
- **Auth**: `sigv4`
- **Signature**: `def list_memberships(principal_id: str, *, next_token: str | None = None, max_results: int | None = None, identity_store_id: str | None = None, identity_center_region: str | None = None, resource_types: list[ResourceTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `principal_id`
- **Params**: `principal_id` — query `principalId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `identity_store_id` — query `identityStoreId` · `identity_center_region` — query `identityCenterRegion` · `resource_types` — query `resourceTypes`
- **Returns (parsed)**: `ListMembershipsResponse`
- **Returns (raw)**: `ApiResult[ListMembershipsResponse, ListMembershipsErrorBody]`
- **Error**: `ListMembershipsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeOrStr` | `amazon_deadline_cloud/models/enums/resource_type.py` |
| `ListMembershipsResponse` | `amazon_deadline_cloud/models/list_memberships_response.py` |
| `ListMembershipsErrorBody` | `amazon_deadline_cloud/errors/list_memberships_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.list_session_actions

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/session-actions`
- **Auth**: `sigv4`
- **Signature**: `def list_session_actions(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, session_id: str | None = None, task_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `session_id` — query `sessionId` · `task_id` — query `taskId`
- **Returns (parsed)**: `ListSessionActionsResponse`
- **Returns (raw)**: `ApiResult[ListSessionActionsResponse, ListSessionActionsErrorBody]`
- **Error**: `ListSessionActionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSessionActionsResponse` | `amazon_deadline_cloud/models/list_session_actions_response.py` |
| `ListSessionActionsErrorBody` | `amazon_deadline_cloud/errors/list_session_actions_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.list_step_consumers

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/consumers`
- **Auth**: `sigv4`
- **Signature**: `def list_step_consumers(farm_id: str, queue_id: str, job_id: str, step_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `step_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `step_id` — path `stepId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListStepConsumersResponse`
- **Returns (raw)**: `ApiResult[ListStepConsumersResponse, ListStepConsumersErrorBody]`
- **Error**: `ListStepConsumersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStepConsumersResponse` | `amazon_deadline_cloud/models/list_step_consumers_response.py` |
| `ListStepConsumersErrorBody` | `amazon_deadline_cloud/errors/list_step_consumers_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.list_step_dependencies

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/jobs/{jobId}/steps/{stepId}/dependencies`
- **Auth**: `sigv4`
- **Signature**: `def list_step_dependencies(farm_id: str, queue_id: str, job_id: str, step_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `job_id`, `step_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `job_id` — path `jobId` · `step_id` — path `stepId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListStepDependenciesResponse`
- **Returns (raw)**: `ApiResult[ListStepDependenciesResponse, ListStepDependenciesErrorBody]`
- **Error**: `ListStepDependenciesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStepDependenciesResponse` | `amazon_deadline_cloud/models/list_step_dependencies_response.py` |
| `ListStepDependenciesErrorBody` | `amazon_deadline_cloud/errors/list_step_dependencies_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.start_sessions_statistics_aggregation

- **Route**: `POST /2023-10-12/farms/{farmId}/sessions-statistics-aggregation`
- **Auth**: `sigv4`
- **Signature**: `def start_sessions_statistics_aggregation(farm_id: str, *, body: FarmsSessionsStatisticsAggregation20231012Request | FarmsSessionsStatisticsAggregation20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `StartSessionsStatisticsAggregationResponse`
- **Returns (raw)**: `ApiResult[StartSessionsStatisticsAggregationResponse, StartSessionsStatisticsAggregationErrorBody]`
- **Error**: `StartSessionsStatisticsAggregationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsSessionsStatisticsAggregation20231012Request` | `amazon_deadline_cloud/models/farms_sessions_statistics_aggregation20231012_request.py` |
| `FarmsSessionsStatisticsAggregation20231012RequestDict` | `amazon_deadline_cloud/models/farms_sessions_statistics_aggregation20231012_request.py` |
| `StartSessionsStatisticsAggregationResponse` | `amazon_deadline_cloud/models/start_sessions_statistics_aggregation_response.py` |
| `StartSessionsStatisticsAggregationErrorBody` | `amazon_deadline_cloud/errors/start_sessions_statistics_aggregation_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.update_monitor_settings

- **Route**: `PATCH /2023-10-12/monitors/{monitorId}/settings`
- **Auth**: `sigv4`
- **Signature**: `def update_monitor_settings(monitor_id: str, *, body: MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_id`
- **Params**: `monitor_id` — path `monitorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMonitorSettingsErrorBody]`
- **Error**: `UpdateMonitorSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MonitorsSettings20231012Request` | `amazon_deadline_cloud/models/monitors_settings20231012_request.py` |
| `MonitorsSettings20231012RequestDict` | `amazon_deadline_cloud/models/monitors_settings20231012_request.py` |
| `UpdateMonitorSettingsErrorBody` | `amazon_deadline_cloud/errors/update_monitor_settings_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.operations.update_worker_schedule

- **Route**: `PATCH /2023-10-12/farms/{farmId}/fleets/{fleetId}/workers/{workerId}/schedule`
- **Auth**: `sigv4`
- **Signature**: `def update_worker_schedule(farm_id: str, fleet_id: str, worker_id: str, *, body: FarmsFleetsWorkersWorkerIdSchedule20231012Request | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`, `worker_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `worker_id` — path `workerId` · `body` — JSON body
- **Returns (parsed)**: `UpdateWorkerScheduleResponse`
- **Returns (raw)**: `ApiResult[UpdateWorkerScheduleResponse, UpdateWorkerScheduleErrorBody]`
- **Error**: `UpdateWorkerScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleetsWorkersWorkerIdSchedule20231012Request` | `amazon_deadline_cloud/models/farms_fleets_workers_worker_id_schedule20231012_request.py` |
| `FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict` | `amazon_deadline_cloud/models/farms_fleets_workers_worker_id_schedule20231012_request.py` |
| `UpdateWorkerScheduleResponse` | `amazon_deadline_cloud/models/update_worker_schedule_response.py` |
| `UpdateWorkerScheduleErrorBody` | `amazon_deadline_cloud/errors/update_worker_schedule_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

