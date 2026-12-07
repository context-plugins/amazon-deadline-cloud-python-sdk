<!-- Generated file — do not edit; regenerated with the SDK. -->

# Fleets — operations

Accessor: `client.fleets` · Source: `amazon_deadline_cloud/apis/fleets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fleets.create_fleet

- **Route**: `POST /2023-10-12/farms/{farmId}/fleets`
- **Auth**: `sigv4`
- **Signature**: `def create_fleet(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateFleetResponse`
- **Returns (raw)**: `ApiResult[CreateFleetResponse, CreateFleetErrorBody]`
- **Error**: `CreateFleetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleets20231012Request` | `amazon_deadline_cloud/models/farms_fleets20231012_request.py` |
| `FarmsFleets20231012RequestDict` | `amazon_deadline_cloud/models/farms_fleets20231012_request.py` |
| `CreateFleetResponse` | `amazon_deadline_cloud/models/create_fleet_response.py` |
| `CreateFleetErrorBody` | `amazon_deadline_cloud/errors/create_fleet_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.fleets.delete_fleet

- **Route**: `DELETE /2023-10-12/farms/{farmId}/fleets/{fleetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_fleet(farm_id: str, fleet_id: str, *, x_amz_client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `x_amz_client_token` — header `X-Amz-Client-Token`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFleetErrorBody]`
- **Error**: `DeleteFleetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFleetErrorBody` | `amazon_deadline_cloud/errors/delete_fleet_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.fleets.get_fleet

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets/{fleetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_fleet(farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId`
- **Returns (parsed)**: `GetFleetResponse`
- **Returns (raw)**: `ApiResult[GetFleetResponse, GetFleetErrorBody]`
- **Error**: `GetFleetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFleetResponse` | `amazon_deadline_cloud/models/get_fleet_response.py` |
| `GetFleetErrorBody` | `amazon_deadline_cloud/errors/get_fleet_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.fleets.list_fleets

- **Route**: `GET /2023-10-12/farms/{farmId}/fleets`
- **Auth**: `sigv4`
- **Signature**: `def list_fleets(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, display_name: str | None = None, status: StatusListFleetsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `principal_id` — query `principalId` · `display_name` — query `displayName` · `status` — query
- **Returns (parsed)**: `ListFleetsResponse`
- **Returns (raw)**: `ApiResult[ListFleetsResponse, ListFleetsErrorBody]`
- **Error**: `ListFleetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListFleetsOrStr` | `amazon_deadline_cloud/models/enums/status_list_fleets.py` |
| `ListFleetsResponse` | `amazon_deadline_cloud/models/list_fleets_response.py` |
| `ListFleetsErrorBody` | `amazon_deadline_cloud/errors/list_fleets_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.fleets.update_fleet

- **Route**: `PATCH /2023-10-12/farms/{farmId}/fleets/{fleetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_fleet(farm_id: str, fleet_id: str, *, x_amz_client_token: str | None = None, body: FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `fleet_id`
- **Params**: `farm_id` — path `farmId` · `fleet_id` — path `fleetId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFleetErrorBody]`
- **Error**: `UpdateFleetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsFleets20231012RequestUpdateFleet` | `amazon_deadline_cloud/models/farms_fleets20231012_request_update_fleet.py` |
| `FarmsFleets20231012RequestUpdateFleetDict` | `amazon_deadline_cloud/models/farms_fleets20231012_request_update_fleet.py` |
| `UpdateFleetErrorBody` | `amazon_deadline_cloud/errors/update_fleet_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

