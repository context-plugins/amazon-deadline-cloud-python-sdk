<!-- Generated file — do not edit; regenerated with the SDK. -->

# StorageProfiles — operations

Accessor: `client.storage_profiles` · Source: `amazon_deadline_cloud/apis/storage_profiles.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.storage_profiles.create_storage_profile

- **Route**: `POST /2023-10-12/farms/{farmId}/storage-profiles`
- **Auth**: `sigv4`
- **Signature**: `def create_storage_profile(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateStorageProfileResponse`
- **Returns (raw)**: `ApiResult[CreateStorageProfileResponse, CreateStorageProfileErrorBody]`
- **Error**: `CreateStorageProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsStorageProfiles20231012Request` | `amazon_deadline_cloud/models/farms_storage_profiles20231012_request.py` |
| `FarmsStorageProfiles20231012RequestDict` | `amazon_deadline_cloud/models/farms_storage_profiles20231012_request.py` |
| `CreateStorageProfileResponse` | `amazon_deadline_cloud/models/create_storage_profile_response.py` |
| `CreateStorageProfileErrorBody` | `amazon_deadline_cloud/errors/create_storage_profile_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_deadline_cloud/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.storage_profiles.delete_storage_profile

- **Route**: `DELETE /2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_storage_profile(farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `storage_profile_id`
- **Params**: `farm_id` — path `farmId` · `storage_profile_id` — path `storageProfileId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteStorageProfileErrorBody]`
- **Error**: `DeleteStorageProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStorageProfileErrorBody` | `amazon_deadline_cloud/errors/delete_storage_profile_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.storage_profiles.get_storage_profile

- **Route**: `GET /2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def get_storage_profile(farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `storage_profile_id`
- **Params**: `farm_id` — path `farmId` · `storage_profile_id` — path `storageProfileId`
- **Returns (parsed)**: `GetStorageProfileResponse`
- **Returns (raw)**: `ApiResult[GetStorageProfileResponse, GetStorageProfileErrorBody]`
- **Error**: `GetStorageProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStorageProfileResponse` | `amazon_deadline_cloud/models/get_storage_profile_response.py` |
| `GetStorageProfileErrorBody` | `amazon_deadline_cloud/errors/get_storage_profile_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.storage_profiles.get_storage_profile_for_queue

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/storage-profiles/{storageProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def get_storage_profile_for_queue(farm_id: str, queue_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`, `storage_profile_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `storage_profile_id` — path `storageProfileId`
- **Returns (parsed)**: `GetStorageProfileForQueueResponse`
- **Returns (raw)**: `ApiResult[GetStorageProfileForQueueResponse, GetStorageProfileForQueueErrorBody]`
- **Error**: `GetStorageProfileForQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStorageProfileForQueueResponse` | `amazon_deadline_cloud/models/get_storage_profile_for_queue_response.py` |
| `GetStorageProfileForQueueErrorBody` | `amazon_deadline_cloud/errors/get_storage_profile_for_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.storage_profiles.list_storage_profiles

- **Route**: `GET /2023-10-12/farms/{farmId}/storage-profiles`
- **Auth**: `sigv4`
- **Signature**: `def list_storage_profiles(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListStorageProfilesResponse`
- **Returns (raw)**: `ApiResult[ListStorageProfilesResponse, ListStorageProfilesErrorBody]`
- **Error**: `ListStorageProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStorageProfilesResponse` | `amazon_deadline_cloud/models/list_storage_profiles_response.py` |
| `ListStorageProfilesErrorBody` | `amazon_deadline_cloud/errors/list_storage_profiles_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.storage_profiles.list_storage_profiles_for_queue

- **Route**: `GET /2023-10-12/farms/{farmId}/queues/{queueId}/storage-profiles`
- **Auth**: `sigv4`
- **Signature**: `def list_storage_profiles_for_queue(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `queue_id`
- **Params**: `farm_id` — path `farmId` · `queue_id` — path `queueId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListStorageProfilesForQueueResponse`
- **Returns (raw)**: `ApiResult[ListStorageProfilesForQueueResponse, ListStorageProfilesForQueueErrorBody]`
- **Error**: `ListStorageProfilesForQueueErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStorageProfilesForQueueResponse` | `amazon_deadline_cloud/models/list_storage_profiles_for_queue_response.py` |
| `ListStorageProfilesForQueueErrorBody` | `amazon_deadline_cloud/errors/list_storage_profiles_for_queue_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.storage_profiles.update_storage_profile

- **Route**: `PATCH /2023-10-12/farms/{farmId}/storage-profiles/{storageProfileId}`
- **Auth**: `sigv4`
- **Signature**: `def update_storage_profile(farm_id: str, storage_profile_id: str, *, x_amz_client_token: str | None = None, body: FarmsStorageProfiles20231012RequestUpdateStorageProfile | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `storage_profile_id`
- **Params**: `farm_id` — path `farmId` · `storage_profile_id` — path `storageProfileId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateStorageProfileErrorBody]`
- **Error**: `UpdateStorageProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsStorageProfiles20231012RequestUpdateStorageProfile` | `amazon_deadline_cloud/models/farms_storage_profiles20231012_request_update_storage_profile.py` |
| `FarmsStorageProfiles20231012RequestUpdateStorageProfileDict` | `amazon_deadline_cloud/models/farms_storage_profiles20231012_request_update_storage_profile.py` |
| `UpdateStorageProfileErrorBody` | `amazon_deadline_cloud/errors/update_storage_profile_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

