<!-- Generated file — do not edit; regenerated with the SDK. -->

# Budgets — operations

Accessor: `client.budgets` · Source: `amazon_deadline_cloud/apis/budgets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.budgets.create_budget

- **Route**: `POST /2023-10-12/farms/{farmId}/budgets`
- **Auth**: `sigv4`
- **Signature**: `def create_budget(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateBudgetResponse`
- **Returns (raw)**: `ApiResult[CreateBudgetResponse, CreateBudgetErrorBody]`
- **Error**: `CreateBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsBudgets20231012Request` | `amazon_deadline_cloud/models/farms_budgets20231012_request.py` |
| `FarmsBudgets20231012RequestDict` | `amazon_deadline_cloud/models/farms_budgets20231012_request.py` |
| `CreateBudgetResponse` | `amazon_deadline_cloud/models/create_budget_response.py` |
| `CreateBudgetErrorBody` | `amazon_deadline_cloud/errors/create_budget_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_deadline_cloud/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.budgets.delete_budget

- **Route**: `DELETE /2023-10-12/farms/{farmId}/budgets/{budgetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_budget(farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `budget_id`
- **Params**: `farm_id` — path `farmId` · `budget_id` — path `budgetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteBudgetErrorBody]`
- **Error**: `DeleteBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBudgetErrorBody` | `amazon_deadline_cloud/errors/delete_budget_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.budgets.get_budget

- **Route**: `GET /2023-10-12/farms/{farmId}/budgets/{budgetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_budget(farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `budget_id`
- **Params**: `farm_id` — path `farmId` · `budget_id` — path `budgetId`
- **Returns (parsed)**: `GetBudgetResponse`
- **Returns (raw)**: `ApiResult[GetBudgetResponse, GetBudgetErrorBody]`
- **Error**: `GetBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBudgetResponse` | `amazon_deadline_cloud/models/get_budget_response.py` |
| `GetBudgetErrorBody` | `amazon_deadline_cloud/errors/get_budget_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.budgets.list_budgets

- **Route**: `GET /2023-10-12/farms/{farmId}/budgets`
- **Auth**: `sigv4`
- **Signature**: `def list_budgets(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, status: StatusListBudgetsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`
- **Params**: `farm_id` — path `farmId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `status` — query
- **Returns (parsed)**: `ListBudgetsResponse`
- **Returns (raw)**: `ApiResult[ListBudgetsResponse, ListBudgetsErrorBody]`
- **Error**: `ListBudgetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListBudgetsOrStr` | `amazon_deadline_cloud/models/enums/status_list_budgets.py` |
| `ListBudgetsResponse` | `amazon_deadline_cloud/models/list_budgets_response.py` |
| `ListBudgetsErrorBody` | `amazon_deadline_cloud/errors/list_budgets_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.budgets.update_budget

- **Route**: `PATCH /2023-10-12/farms/{farmId}/budgets/{budgetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_budget(farm_id: str, budget_id: str, *, x_amz_client_token: str | None = None, body: FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `farm_id`, `budget_id`
- **Params**: `farm_id` — path `farmId` · `budget_id` — path `budgetId` · `x_amz_client_token` — header `X-Amz-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateBudgetErrorBody]`
- **Error**: `UpdateBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FarmsBudgets20231012RequestUpdateBudget` | `amazon_deadline_cloud/models/farms_budgets20231012_request_update_budget.py` |
| `FarmsBudgets20231012RequestUpdateBudgetDict` | `amazon_deadline_cloud/models/farms_budgets20231012_request_update_budget.py` |
| `UpdateBudgetErrorBody` | `amazon_deadline_cloud/errors/update_budget_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

