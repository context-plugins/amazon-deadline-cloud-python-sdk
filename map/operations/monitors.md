<!-- Generated file — do not edit; regenerated with the SDK. -->

# Monitors — operations

Accessor: `client.monitors` · Source: `amazon_deadline_cloud/apis/monitors.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.monitors.create_monitor

- **Route**: `POST /2023-10-12/monitors`
- **Auth**: `sigv4`
- **Signature**: `def create_monitor(*, x_amz_client_token: str | None = None, body: Monitors20231012Request | Monitors20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateMonitorResponse`
- **Returns (raw)**: `ApiResult[CreateMonitorResponse, CreateMonitorErrorBody]`
- **Error**: `CreateMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Monitors20231012Request` | `amazon_deadline_cloud/models/monitors20231012_request.py` |
| `Monitors20231012RequestDict` | `amazon_deadline_cloud/models/monitors20231012_request.py` |
| `CreateMonitorResponse` | `amazon_deadline_cloud/models/create_monitor_response.py` |
| `CreateMonitorErrorBody` | `amazon_deadline_cloud/errors/create_monitor_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_deadline_cloud/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.monitors.delete_monitor

- **Route**: `DELETE /2023-10-12/monitors/{monitorId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_monitor(monitor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_id`
- **Params**: `monitor_id` — path `monitorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMonitorErrorBody]`
- **Error**: `DeleteMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMonitorErrorBody` | `amazon_deadline_cloud/errors/delete_monitor_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.monitors.get_monitor

- **Route**: `GET /2023-10-12/monitors/{monitorId}`
- **Auth**: `sigv4`
- **Signature**: `def get_monitor(monitor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_id`
- **Params**: `monitor_id` — path `monitorId`
- **Returns (parsed)**: `GetMonitorResponse`
- **Returns (raw)**: `ApiResult[GetMonitorResponse, GetMonitorErrorBody]`
- **Error**: `GetMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMonitorResponse` | `amazon_deadline_cloud/models/get_monitor_response.py` |
| `GetMonitorErrorBody` | `amazon_deadline_cloud/errors/get_monitor_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.monitors.list_monitors

- **Route**: `GET /2023-10-12/monitors`
- **Auth**: `sigv4`
- **Signature**: `def list_monitors(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMonitorsResponse`
- **Returns (raw)**: `ApiResult[ListMonitorsResponse, ListMonitorsErrorBody]`
- **Error**: `ListMonitorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMonitorsResponse` | `amazon_deadline_cloud/models/list_monitors_response.py` |
| `ListMonitorsErrorBody` | `amazon_deadline_cloud/errors/list_monitors_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.monitors.update_monitor

- **Route**: `PATCH /2023-10-12/monitors/{monitorId}`
- **Auth**: `sigv4`
- **Signature**: `def update_monitor(monitor_id: str, *, body: Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_id`
- **Params**: `monitor_id` — path `monitorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMonitorErrorBody]`
- **Error**: `UpdateMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Monitors20231012RequestUpdateMonitor` | `amazon_deadline_cloud/models/monitors20231012_request_update_monitor.py` |
| `Monitors20231012RequestUpdateMonitorDict` | `amazon_deadline_cloud/models/monitors20231012_request_update_monitor.py` |
| `UpdateMonitorErrorBody` | `amazon_deadline_cloud/errors/update_monitor_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

