<!-- Generated file — do not edit; regenerated with the SDK. -->

# MeteredProducts — operations

Accessor: `client.metered_products` · Source: `amazon_deadline_cloud/apis/metered_products.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metered_products.delete_metered_product

- **Route**: `DELETE /2023-10-12/license-endpoints/{licenseEndpointId}/metered-products/{productId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_metered_product(license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `license_endpoint_id`, `product_id`
- **Params**: `license_endpoint_id` — path `licenseEndpointId` · `product_id` — path `productId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMeteredProductErrorBody]`
- **Error**: `DeleteMeteredProductErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMeteredProductErrorBody` | `amazon_deadline_cloud/errors/delete_metered_product_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.metered_products.list_available_metered_products

- **Route**: `GET /2023-10-12/metered-products`
- **Auth**: `sigv4`
- **Signature**: `def list_available_metered_products(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAvailableMeteredProductsResponse`
- **Returns (raw)**: `ApiResult[ListAvailableMeteredProductsResponse, ListAvailableMeteredProductsErrorBody]`
- **Error**: `ListAvailableMeteredProductsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAvailableMeteredProductsResponse` | `amazon_deadline_cloud/models/list_available_metered_products_response.py` |
| `ListAvailableMeteredProductsErrorBody` | `amazon_deadline_cloud/errors/list_available_metered_products_error.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.metered_products.list_metered_products

- **Route**: `GET /2023-10-12/license-endpoints/{licenseEndpointId}/metered-products`
- **Auth**: `sigv4`
- **Signature**: `def list_metered_products(license_endpoint_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `license_endpoint_id`
- **Params**: `license_endpoint_id` — path `licenseEndpointId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMeteredProductsResponse`
- **Returns (raw)**: `ApiResult[ListMeteredProductsResponse, ListMeteredProductsErrorBody]`
- **Error**: `ListMeteredProductsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMeteredProductsResponse` | `amazon_deadline_cloud/models/list_metered_products_response.py` |
| `ListMeteredProductsErrorBody` | `amazon_deadline_cloud/errors/list_metered_products_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

### client.metered_products.put_metered_product

- **Route**: `PUT /2023-10-12/license-endpoints/{licenseEndpointId}/metered-products/{productId}`
- **Auth**: `sigv4`
- **Signature**: `def put_metered_product(license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `license_endpoint_id`, `product_id`
- **Params**: `license_endpoint_id` — path `licenseEndpointId` · `product_id` — path `productId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutMeteredProductErrorBody]`
- **Error**: `PutMeteredProductErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutMeteredProductErrorBody` | `amazon_deadline_cloud/errors/put_metered_product_error.py` |
| `ValidationException` | `amazon_deadline_cloud/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_deadline_cloud/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_deadline_cloud/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_deadline_cloud/models/throttling_exception.py` |
| `InternalServerErrorException` | `amazon_deadline_cloud/models/internal_server_error_exception.py` |

