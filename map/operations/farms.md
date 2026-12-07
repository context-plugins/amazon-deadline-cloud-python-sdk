<!-- Generated file — do not edit; regenerated with the SDK. -->

# Farms — operations

Accessor: `client.farms` · Source: `amazon_deadline_cloud/apis/farms.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.farms.create_farm

- **Route**: `POST /2023-10-12/farms`
- **Auth**: `sigv4`
- **Signature**: `def create_farm(*, x_amz_client_token: str | None = None, body: Farms20231012Request | Farms20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateFarmResponse`
- **Returns (raw)**: `ApiResult[CreateFarmResponse, CreateFarmErrorBody]`
- **Error**: `CreateFarmErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Farms20231012Request` | `amazon_deadline_cloud/models/farms20231012_request.py` |
| `Farms20231012RequestDict` | `amazon_deadline_cloud/models/farms20231012_request.py` |
| `CreateFarmResponse` | `amazon_deadline_cloud/models/create_farm_response.py` |
| `CreateFarmErrorBody` | `amazon_deadline_cloud/errors/create_farm_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_deadline_cloud/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.farms.delete_farm

- **Route**: `DELETE /2023-10-12/farms/{farmId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_farm(farm_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFarmErrorBody]`
- **Error**: `DeleteFarmErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFarmErrorBody` | `amazon_deadline_cloud/errors/delete_farm_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.farms.get_farm

- **Route**: `GET /2023-10-12/farms/{farmId}`
- **Auth**: `sigv4`
- **Signature**: `def get_farm(farm_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId`
- **Returns (parsed)**: `GetFarmResponse`
- **Returns (raw)**: `ApiResult[GetFarmResponse, GetFarmErrorBody]`
- **Error**: `GetFarmErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFarmResponse` | `amazon_deadline_cloud/models/get_farm_response.py` |
| `GetFarmErrorBody` | `amazon_deadline_cloud/errors/get_farm_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.farms.list_farms

- **Route**: `GET /2023-10-12/farms`
- **Auth**: `sigv4`
- **Signature**: `def list_farms(*, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `principal_id` — query `principalId`
- **Returns (parsed)**: `ListFarmsResponse`
- **Returns (raw)**: `ApiResult[ListFarmsResponse, ListFarmsErrorBody]`
- **Error**: `ListFarmsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFarmsResponse` | `amazon_deadline_cloud/models/list_farms_response.py` |
| `ListFarmsErrorBody` | `amazon_deadline_cloud/errors/list_farms_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.farms.update_farm

- **Route**: `PATCH /2023-10-12/farms/{farmId}`
- **Auth**: `sigv4`
- **Signature**: `def update_farm(farm_id: str, *, body: Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFarmErrorBody]`
- **Error**: `UpdateFarmErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Farms20231012RequestUpdateFarm` | `amazon_deadline_cloud/models/farms20231012_request_update_farm.py` |
| `Farms20231012RequestUpdateFarmDict` | `amazon_deadline_cloud/models/farms20231012_request_update_farm.py` |
| `UpdateFarmErrorBody` | `amazon_deadline_cloud/errors/update_farm_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

