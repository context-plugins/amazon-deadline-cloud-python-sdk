<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseEndpoints — operations

Accessor: `client.license_endpoints` · Source: `amazon_deadline_cloud/apis/license_endpoints.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_endpoints.create_license_endpoint

- **Route**: `POST /2023-10-12/license-endpoints`
- **Auth**: `sigv4`
- **Signature**: `def create_license_endpoint(*, x_amz_client_token: str | None = None, body: LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateLicenseEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateLicenseEndpointResponse, CreateLicenseEndpointErrorBody]`
- **Error**: `CreateLicenseEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseEndpoints20231012Request` | `amazon_deadline_cloud/models/license_endpoints20231012_request.py` |
| `LicenseEndpoints20231012RequestDict` | `amazon_deadline_cloud/models/license_endpoints20231012_request.py` |
| `CreateLicenseEndpointResponse` | `amazon_deadline_cloud/models/create_license_endpoint_response.py` |
| `CreateLicenseEndpointErrorBody` | `amazon_deadline_cloud/errors/create_license_endpoint_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi` | `amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.license_endpoints.delete_license_endpoint

- **Route**: `DELETE /2023-10-12/license-endpoints/{licenseEndpointId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_license_endpoint(license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `license_endpoint_id`
- **Params**: `license_endpoint_id` — path `licenseEndpointId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLicenseEndpointErrorBody]`
- **Error**: `DeleteLicenseEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLicenseEndpointErrorBody` | `amazon_deadline_cloud/errors/delete_license_endpoint_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_deadline_cloud/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.license_endpoints.get_license_endpoint

- **Route**: `GET /2023-10-12/license-endpoints/{licenseEndpointId}`
- **Auth**: `sigv4`
- **Signature**: `def get_license_endpoint(license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `license_endpoint_id`
- **Params**: `license_endpoint_id` — path `licenseEndpointId`
- **Returns (parsed)**: `GetLicenseEndpointResponse`
- **Returns (raw)**: `ApiResult[GetLicenseEndpointResponse, GetLicenseEndpointErrorBody]`
- **Error**: `GetLicenseEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLicenseEndpointResponse` | `amazon_deadline_cloud/models/get_license_endpoint_response.py` |
| `GetLicenseEndpointErrorBody` | `amazon_deadline_cloud/errors/get_license_endpoint_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.license_endpoints.list_license_endpoints

- **Route**: `GET /2023-10-12/license-endpoints`
- **Auth**: `sigv4`
- **Signature**: `def list_license_endpoints(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListLicenseEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListLicenseEndpointsResponse, ListLicenseEndpointsErrorBody]`
- **Error**: `ListLicenseEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLicenseEndpointsResponse` | `amazon_deadline_cloud/models/list_license_endpoints_response.py` |
| `ListLicenseEndpointsErrorBody` | `amazon_deadline_cloud/errors/list_license_endpoints_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

