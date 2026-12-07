<!-- Generated file — do not edit; regenerated with the SDK. -->

# Limits — operations

Accessor: `client.limits` · Source: `amazon_deadline_cloud/apis/limits.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.limits.create_limit

- **Route**: `POST /2023-10-12/farms/{farmId}/limits`
- **Auth**: `sigv4`
- **Signature**: `def create_limit(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateLimitResponse`
- **Returns (raw)**: `ApiResult[CreateLimitResponse, CreateLimitErrorBody]`
- **Error**: `CreateLimitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsLimits20231012Request` | `amazon_deadline_cloud/models/farms_limits20231012_request.py` |
| `FarmsLimits20231012RequestDict` | `amazon_deadline_cloud/models/farms_limits20231012_request.py` |
| `CreateLimitResponse` | `amazon_deadline_cloud/models/create_limit_response.py` |
| `CreateLimitErrorBody` | `amazon_deadline_cloud/errors/create_limit_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_deadline_cloud/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.limits.delete_limit

- **Route**: `DELETE /2023-10-12/farms/{farmId}/limits/{limitId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_limit(farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `limit_id`
- **Params**: `farm_id` — path `farmId` · `limit_id` — path `limitId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLimitErrorBody]`
- **Error**: `DeleteLimitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLimitErrorBody` | `amazon_deadline_cloud/errors/delete_limit_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.limits.get_limit

- **Route**: `GET /2023-10-12/farms/{farmId}/limits/{limitId}`
- **Auth**: `sigv4`
- **Signature**: `def get_limit(farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `limit_id`
- **Params**: `farm_id` — path `farmId` · `limit_id` — path `limitId`
- **Returns (parsed)**: `GetLimitResponse`
- **Returns (raw)**: `ApiResult[GetLimitResponse, GetLimitErrorBody]`
- **Error**: `GetLimitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLimitResponse` | `amazon_deadline_cloud/models/get_limit_response.py` |
| `GetLimitErrorBody` | `amazon_deadline_cloud/errors/get_limit_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.limits.list_limits

- **Route**: `GET /2023-10-12/farms/{farmId}/limits`
- **Auth**: `sigv4`
- **Signature**: `def list_limits(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListLimitsResponse`
- **Returns (raw)**: `ApiResult[ListLimitsResponse, ListLimitsErrorBody]`
- **Error**: `ListLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLimitsResponse` | `amazon_deadline_cloud/models/list_limits_response.py` |
| `ListLimitsErrorBody` | `amazon_deadline_cloud/errors/list_limits_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.limits.update_limit

- **Route**: `PATCH /2023-10-12/farms/{farmId}/limits/{limitId}`
- **Auth**: `sigv4`
- **Signature**: `def update_limit(farm_id: str, limit_id: str, *, body: FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `limit_id`
- **Params**: `farm_id` — path `farmId` · `limit_id` — path `limitId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateLimitErrorBody]`
- **Error**: `UpdateLimitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsLimits20231012RequestUpdateLimit` | `amazon_deadline_cloud/models/farms_limits20231012_request_update_limit.py` |
| `FarmsLimits20231012RequestUpdateLimitDict` | `amazon_deadline_cloud/models/farms_limits20231012_request_update_limit.py` |
| `UpdateLimitErrorBody` | `amazon_deadline_cloud/errors/update_limit_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

