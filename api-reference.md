# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonDeadlineCloudClient](amazon_deadline_cloud/client.py)

## Budgets

> Source: [Budgets](amazon_deadline_cloud/apis/budgets.py)

<details>
<summary><code>def create_budget(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateBudgetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a budget to set spending thresholds for your rendering activity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.budgets.create_budget("some example string")
    # TODO: Handle 'response' of type CreateBudgetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBudgetErrorBody
```

**Async**

```python
try:
    response = await async_client.budgets.create_budget("some example string")
    # TODO: Handle 'response' of type CreateBudgetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to include in this budget. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsBudgets20231012Request](amazon_deadline_cloud/models/farms_budgets20231012_request.py) \| [FarmsBudgets20231012RequestDict](amazon_deadline_cloud/models/farms_budgets20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateBudgetResponse](amazon_deadline_cloud/models/create_budget_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateBudgetErrorBody](amazon_deadline_cloud/errors/create_budget_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_deadline_cloud/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_budget(farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a budget.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.budgets.delete_budget("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBudgetErrorBody
```

**Async**

```python
try:
    response = await async_client.budgets.delete_budget("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to remove from the budget. |
| <code>budget_id</code> | <code>str</code> | The budget ID of the budget to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteBudgetErrorBody](amazon_deadline_cloud/errors/delete_budget_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_budget(farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetBudgetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a budget.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.budgets.get_budget("some example string", "some example string")
    # TODO: Handle 'response' of type GetBudgetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBudgetErrorBody
```

**Async**

```python
try:
    response = await async_client.budgets.get_budget("some example string", "some example string")
    # TODO: Handle 'response' of type GetBudgetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm connected to the budget. |
| <code>budget_id</code> | <code>str</code> | The budget ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetBudgetResponse](amazon_deadline_cloud/models/get_budget_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetBudgetErrorBody](amazon_deadline_cloud/errors/get_budget_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_budgets(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, status: StatusListBudgetsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListBudgetsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of budgets in a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.budgets.list_budgets("some example string")
    # TODO: Handle 'response' of type ListBudgetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBudgetsErrorBody
```

**Async**

```python
try:
    response = await async_client.budgets.list_budgets("some example string")
    # TODO: Handle 'response' of type ListBudgetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBudgetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID associated with the budgets. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListBudgetsOrStr](amazon_deadline_cloud/models/enums/status_list_budgets.py) \| None</code> | The status to list for the budgets.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListBudgetsResponse](amazon_deadline_cloud/models/list_budgets_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListBudgetsErrorBody](amazon_deadline_cloud/errors/list_budgets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_budget(farm_id: str, budget_id: str, *, x_amz_client_token: str | None = None, body: FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a budget that sets spending thresholds for rendering activity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.budgets.update_budget("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBudgetErrorBody
```

**Async**

```python
try:
    response = await async_client.budgets.update_budget("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the budget to update. |
| <code>budget_id</code> | <code>str</code> | The budget ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsBudgets20231012RequestUpdateBudget](amazon_deadline_cloud/models/farms_budgets20231012_request_update_budget.py) \| [FarmsBudgets20231012RequestUpdateBudgetDict](amazon_deadline_cloud/models/farms_budgets20231012_request_update_budget.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateBudgetErrorBody](amazon_deadline_cloud/errors/update_budget_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Environments

> Source: [Environments](amazon_deadline_cloud/apis/environments.py)

<details>
<summary><code>def create_queue_environment(farm_id: str, queue_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesEnvironments20231012Request | FarmsQueuesEnvironments20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateQueueEnvironmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an environment for a queue that defines how jobs in the queue run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.environments.create_queue_environment("some example string", "some example string")
    # TODO: Handle 'response' of type CreateQueueEnvironmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.environments.create_queue_environment("some example string", "some example string")
    # TODO: Handle 'response' of type CreateQueueEnvironmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to connect to the environment. |
| <code>queue_id</code> | <code>str</code> | The queue ID to connect the queue and environment. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesEnvironments20231012Request](amazon_deadline_cloud/models/farms_queues_environments20231012_request.py) \| [FarmsQueuesEnvironments20231012RequestDict](amazon_deadline_cloud/models/farms_queues_environments20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateQueueEnvironmentResponse](amazon_deadline_cloud/models/create_queue_environment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateQueueEnvironmentErrorBody](amazon_deadline_cloud/errors/create_queue_environment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_deadline_cloud/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_queue_environment(farm_id: str, queue_id: str, queue_environment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a queue environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.environments.delete_queue_environment(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.environments.delete_queue_environment(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm from which to remove the queue environment. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the queue environment to delete. |
| <code>queue_environment_id</code> | <code>str</code> | The queue environment ID of the queue environment to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteQueueEnvironmentErrorBody](amazon_deadline_cloud/errors/delete_queue_environment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_queue_environment(farm_id: str, queue_id: str, queue_environment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetQueueEnvironmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a queue environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.environments.get_queue_environment(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetQueueEnvironmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.environments.get_queue_environment(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetQueueEnvironmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the queue environment. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the queue environment. |
| <code>queue_environment_id</code> | <code>str</code> | The queue environment ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetQueueEnvironmentResponse](amazon_deadline_cloud/models/get_queue_environment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetQueueEnvironmentErrorBody](amazon_deadline_cloud/errors/get_queue_environment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_queue_environments(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListQueueEnvironmentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists queue environments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.environments.list_queue_environments("some example string", "some example string")
    # TODO: Handle 'response' of type ListQueueEnvironmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueEnvironmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.environments.list_queue_environments("some example string", "some example string")
    # TODO: Handle 'response' of type ListQueueEnvironmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the queue environment list. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the queue environment list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListQueueEnvironmentsResponse](amazon_deadline_cloud/models/list_queue_environments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListQueueEnvironmentsErrorBody](amazon_deadline_cloud/errors/list_queue_environments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_queue_environment(farm_id: str, queue_id: str, queue_environment_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request | FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the queue environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.environments.update_queue_environment(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueEnvironmentErrorBody
```

**Async**

```python
try:
    response = await async_client.environments.update_queue_environment(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the queue environment to update. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the queue environment to update. |
| <code>queue_environment_id</code> | <code>str</code> | The queue environment ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesEnvironmentsQueueEnvironmentId20231012Request](amazon_deadline_cloud/models/farms_queues_environments_queue_environment_id20231012_request.py) \| [FarmsQueuesEnvironmentsQueueEnvironmentId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_environments_queue_environment_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateQueueEnvironmentErrorBody](amazon_deadline_cloud/errors/update_queue_environment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Farms

> Source: [Farms](amazon_deadline_cloud/apis/farms.py)

<details>
<summary><code>def create_farm(*, x_amz_client_token: str | None = None, body: Farms20231012Request | Farms20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFarmResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a farm to allow space for queues and fleets. Farms are the space where the components of your renders gather and are pieced together in the cloud. Farms contain budgets and allow you to enforce permissions. Deadline Cloud farms are a useful container for large projects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.farms.create_farm()
    # TODO: Handle 'response' of type CreateFarmResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFarmErrorBody
```

**Async**

```python
try:
    response = await async_client.farms.create_farm()
    # TODO: Handle 'response' of type CreateFarmResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[Farms20231012Request](amazon_deadline_cloud/models/farms20231012_request.py) \| [Farms20231012RequestDict](amazon_deadline_cloud/models/farms20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateFarmResponse](amazon_deadline_cloud/models/create_farm_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateFarmErrorBody](amazon_deadline_cloud/errors/create_farm_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_deadline_cloud/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_farm(farm_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.farms.delete_farm("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFarmErrorBody
```

**Async**

```python
try:
    response = await async_client.farms.delete_farm("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteFarmErrorBody](amazon_deadline_cloud/errors/delete_farm_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_farm(farm_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetFarmResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.farms.get_farm("some example string")
    # TODO: Handle 'response' of type GetFarmResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFarmErrorBody
```

**Async**

```python
try:
    response = await async_client.farms.get_farm("some example string")
    # TODO: Handle 'response' of type GetFarmResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetFarmResponse](amazon_deadline_cloud/models/get_farm_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetFarmErrorBody](amazon_deadline_cloud/errors/get_farm_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_farms(*, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFarmsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists farms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.farms.list_farms()
    # TODO: Handle 'response' of type ListFarmsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFarmsErrorBody
```

**Async**

```python
try:
    response = await async_client.farms.list_farms()
    # TODO: Handle 'response' of type ListFarmsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFarmsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>principal_id</code> | <code>str \| None</code> | The principal ID of the member to list on the farm.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListFarmsResponse](amazon_deadline_cloud/models/list_farms_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListFarmsErrorBody](amazon_deadline_cloud/errors/list_farms_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_farm(farm_id: str, *, body: Farms20231012RequestUpdateFarm | Farms20231012RequestUpdateFarmDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.farms.update_farm("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFarmErrorBody
```

**Async**

```python
try:
    response = await async_client.farms.update_farm("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>body</code> | <code>[Farms20231012RequestUpdateFarm](amazon_deadline_cloud/models/farms20231012_request_update_farm.py) \| [Farms20231012RequestUpdateFarmDict](amazon_deadline_cloud/models/farms20231012_request_update_farm.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateFarmErrorBody](amazon_deadline_cloud/errors/update_farm_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Fleets

> Source: [Fleets](amazon_deadline_cloud/apis/fleets.py)

<details>
<summary><code>def create_fleet(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsFleets20231012Request | FarmsFleets20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFleetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a fleet. Fleets gather information relating to compute, or capacity, for renders within your farms. You can choose to manage your own capacity or opt to have fleets fully managed by Deadline Cloud.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fleets.create_fleet("some example string")
    # TODO: Handle 'response' of type CreateFleetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFleetErrorBody
```

**Async**

```python
try:
    response = await async_client.fleets.create_fleet("some example string")
    # TODO: Handle 'response' of type CreateFleetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to connect to the fleet. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsFleets20231012Request](amazon_deadline_cloud/models/farms_fleets20231012_request.py) \| [FarmsFleets20231012RequestDict](amazon_deadline_cloud/models/farms_fleets20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateFleetResponse](amazon_deadline_cloud/models/create_fleet_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateFleetErrorBody](amazon_deadline_cloud/errors/create_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet(farm_id: str, fleet_id: str, *, x_amz_client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fleets.delete_fleet("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFleetErrorBody
```

**Async**

```python
try:
    response = await async_client.fleets.delete_fleet("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to remove from the fleet. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the fleet to delete. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteFleetErrorBody](amazon_deadline_cloud/errors/delete_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_fleet(farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetFleetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fleets.get_fleet("some example string", "some example string")
    # TODO: Handle 'response' of type GetFleetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFleetErrorBody
```

**Async**

```python
try:
    response = await async_client.fleets.get_fleet("some example string", "some example string")
    # TODO: Handle 'response' of type GetFleetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm in the fleet. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the fleet to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetFleetResponse](amazon_deadline_cloud/models/get_fleet_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetFleetErrorBody](amazon_deadline_cloud/errors/get_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fleets(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, display_name: str | None = None, status: StatusListFleetsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFleetsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists fleets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fleets.list_fleets("some example string")
    # TODO: Handle 'response' of type ListFleetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetsErrorBody
```

**Async**

```python
try:
    response = await async_client.fleets.list_fleets("some example string")
    # TODO: Handle 'response' of type ListFleetsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the fleets. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>principal_id</code> | <code>str \| None</code> | The principal ID of the members to include in the fleet.<br>**Default**: <code>None</code> |
| <code>display_name</code> | <code>str \| None</code> | The display names of a list of fleets. This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListFleetsOrStr](amazon_deadline_cloud/models/enums/status_list_fleets.py) \| None</code> | The status of the fleet.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListFleetsResponse](amazon_deadline_cloud/models/list_fleets_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListFleetsErrorBody](amazon_deadline_cloud/errors/list_fleets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fleet(farm_id: str, fleet_id: str, *, x_amz_client_token: str | None = None, body: FarmsFleets20231012RequestUpdateFleet | FarmsFleets20231012RequestUpdateFleetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a fleet. Workers that are running when you call UpdateFleet keep the instance type and capabilities that they launched with until they scale in. Deadline Cloud can schedule jobs that you submit after the update on these existing workers, so the new configuration might not take effect immediately. To make sure that all workers use the new configuration, set maxWorkerCount to 0, use the ListWorkers operation to confirm that the fleet has no workers, and then restore maxWorkerCount.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fleets.update_fleet("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFleetErrorBody
```

**Async**

```python
try:
    response = await async_client.fleets.update_fleet("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsFleets20231012RequestUpdateFleet](amazon_deadline_cloud/models/farms_fleets20231012_request_update_fleet.py) \| [FarmsFleets20231012RequestUpdateFleetDict](amazon_deadline_cloud/models/farms_fleets20231012_request_update_fleet.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateFleetErrorBody](amazon_deadline_cloud/errors/update_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_deadline_cloud/apis/jobs.py)

<details>
<summary><code>def create_job(farm_id: str, queue_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobs20231012Request | FarmsQueuesJobs20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a job. A job is a set of instructions that Deadline Cloud uses to schedule and run work on available workers. For more information, see Deadline Cloud jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.create_job("some example string", "some example string")
    # TODO: Handle 'response' of type CreateJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.create_job("some example string", "some example string")
    # TODO: Handle 'response' of type CreateJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to connect to the job. |
| <code>queue_id</code> | <code>str</code> | The ID of the queue that the job is submitted to. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesJobs20231012Request](amazon_deadline_cloud/models/farms_queues_jobs20231012_request.py) \| [FarmsQueuesJobs20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateJobResponse](amazon_deadline_cloud/models/create_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateJobErrorBody](amazon_deadline_cloud/errors/create_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job(farm_id: str, queue_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a Deadline Cloud job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.get_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type GetJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.get_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type GetJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm in the job. |
| <code>queue_id</code> | <code>str</code> | The queue ID associated with the job. |
| <code>job_id</code> | <code>str</code> | The job ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetJobResponse](amazon_deadline_cloud/models/get_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetJobErrorBody](amazon_deadline_cloud/errors/get_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.list_jobs("some example string", "some example string")
    # TODO: Handle 'response' of type ListJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_jobs("some example string", "some example string")
    # TODO: Handle 'response' of type ListJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the jobs. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the job. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>principal_id</code> | <code>str \| None</code> | The principal ID of the members on the jobs.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobsResponse](amazon_deadline_cloud/models/list_jobs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListJobsErrorBody](amazon_deadline_cloud/errors/list_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_job(farm_id: str, queue_id: str, job_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobId20231012Request | FarmsQueuesJobsJobId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a job. When you change the status of the job to ARCHIVED, the job can't be scheduled or archived. An archived jobs and its steps and tasks are deleted after 120 days. The job can't be recovered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.update_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.update_job("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the job to update. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the job to update. |
| <code>job_id</code> | <code>str</code> | The job ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesJobsJobId20231012Request](amazon_deadline_cloud/models/farms_queues_jobs_job_id20231012_request.py) \| [FarmsQueuesJobsJobId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs_job_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateJobErrorBody](amazon_deadline_cloud/errors/update_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseEndpoints

> Source: [LicenseEndpoints](amazon_deadline_cloud/apis/license_endpoints.py)

<details>
<summary><code>def create_license_endpoint(*, x_amz_client_token: str | None = None, body: LicenseEndpoints20231012Request | LicenseEndpoints20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLicenseEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a license endpoint to integrate your various licensed software used for rendering on Deadline Cloud.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.license_endpoints.create_license_endpoint()
    # TODO: Handle 'response' of type CreateLicenseEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.license_endpoints.create_license_endpoint()
    # TODO: Handle 'response' of type CreateLicenseEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[LicenseEndpoints20231012Request](amazon_deadline_cloud/models/license_endpoints20231012_request.py) \| [LicenseEndpoints20231012RequestDict](amazon_deadline_cloud/models/license_endpoints20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateLicenseEndpointResponse](amazon_deadline_cloud/models/create_license_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateLicenseEndpointErrorBody](amazon_deadline_cloud/errors/create_license_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license_endpoint(license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a license endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.license_endpoints.delete_license_endpoint("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.license_endpoints.delete_license_endpoint("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>license_endpoint_id</code> | <code>str</code> | The license endpoint ID of the license endpoint to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteLicenseEndpointErrorBody](amazon_deadline_cloud/errors/delete_license_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_endpoint(license_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetLicenseEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a licence endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.license_endpoints.get_license_endpoint("some example string")
    # TODO: Handle 'response' of type GetLicenseEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.license_endpoints.get_license_endpoint("some example string")
    # TODO: Handle 'response' of type GetLicenseEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>license_endpoint_id</code> | <code>str</code> | The license endpoint ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLicenseEndpointResponse](amazon_deadline_cloud/models/get_license_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetLicenseEndpointErrorBody](amazon_deadline_cloud/errors/get_license_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_endpoints(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLicenseEndpointsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists license endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.license_endpoints.list_license_endpoints()
    # TODO: Handle 'response' of type ListLicenseEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.license_endpoints.list_license_endpoints()
    # TODO: Handle 'response' of type ListLicenseEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLicenseEndpointsResponse](amazon_deadline_cloud/models/list_license_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListLicenseEndpointsErrorBody](amazon_deadline_cloud/errors/list_license_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Limits

> Source: [Limits](amazon_deadline_cloud/apis/limits.py)

<details>
<summary><code>def create_limit(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsLimits20231012Request | FarmsLimits20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLimitResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a limit that manages the distribution of shared resources, such as floating licenses. A limit can throttle work assignments, help manage workloads, and track current usage. Before you use a limit, you must associate the limit with one or more queues. You must add the amountRequirementName to a step in a job template to declare the limit requirement.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.limits.create_limit("some example string")
    # TODO: Handle 'response' of type CreateLimitResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLimitErrorBody
```

**Async**

```python
try:
    response = await async_client.limits.create_limit("some example string")
    # TODO: Handle 'response' of type CreateLimitResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLimitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm that contains the limit. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsLimits20231012Request](amazon_deadline_cloud/models/farms_limits20231012_request.py) \| [FarmsLimits20231012RequestDict](amazon_deadline_cloud/models/farms_limits20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateLimitResponse](amazon_deadline_cloud/models/create_limit_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateLimitErrorBody](amazon_deadline_cloud/errors/create_limit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_deadline_cloud/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_limit(farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a limit from the specified farm. Before you delete a limit you must use the DeleteQueueLimitAssociation operation to remove the association with any queues.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.limits.delete_limit("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLimitErrorBody
```

**Async**

```python
try:
    response = await async_client.limits.delete_limit("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLimitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the limit to delete. |
| <code>limit_id</code> | <code>str</code> | The unique identifier of the limit to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteLimitErrorBody](amazon_deadline_cloud/errors/delete_limit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_limit(farm_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetLimitResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specific limit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.limits.get_limit("some example string", "some example string")
    # TODO: Handle 'response' of type GetLimitResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLimitErrorBody
```

**Async**

```python
try:
    response = await async_client.limits.get_limit("some example string", "some example string")
    # TODO: Handle 'response' of type GetLimitResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLimitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the limit. |
| <code>limit_id</code> | <code>str</code> | The unique identifier of the limit to return. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLimitResponse](amazon_deadline_cloud/models/get_limit_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetLimitErrorBody](amazon_deadline_cloud/errors/get_limit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_limits(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLimitsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of limits defined in the specified farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.limits.list_limits("some example string")
    # TODO: Handle 'response' of type ListLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLimitsErrorBody
```

**Async**

```python
try:
    response = await async_client.limits.list_limits("some example string")
    # TODO: Handle 'response' of type ListLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the limits. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of limits to return in each page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLimitsResponse](amazon_deadline_cloud/models/list_limits_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListLimitsErrorBody](amazon_deadline_cloud/errors/list_limits_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_limit(farm_id: str, limit_id: str, *, body: FarmsLimits20231012RequestUpdateLimit | FarmsLimits20231012RequestUpdateLimitDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the properties of the specified limit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.limits.update_limit("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLimitErrorBody
```

**Async**

```python
try:
    response = await async_client.limits.update_limit("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLimitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the limit. |
| <code>limit_id</code> | <code>str</code> | The unique identifier of the limit to update. |
| <code>body</code> | <code>[FarmsLimits20231012RequestUpdateLimit](amazon_deadline_cloud/models/farms_limits20231012_request_update_limit.py) \| [FarmsLimits20231012RequestUpdateLimitDict](amazon_deadline_cloud/models/farms_limits20231012_request_update_limit.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateLimitErrorBody](amazon_deadline_cloud/errors/update_limit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Members

> Source: [Members](amazon_deadline_cloud/apis/members.py)

<details>
<summary><code>def associate_member_to_farm(farm_id: str, principal_id: str, *, body: FarmsMembers20231012Request | FarmsMembers20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a farm membership level to a member.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.associate_member_to_farm("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToFarmErrorBody
```

**Async**

```python
try:
    response = await async_client.members.associate_member_to_farm("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToFarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The ID of the farm to associate with the member. |
| <code>principal_id</code> | <code>str</code> | The member's principal ID to associate with the farm. |
| <code>body</code> | <code>[FarmsMembers20231012Request](amazon_deadline_cloud/models/farms_members20231012_request.py) \| [FarmsMembers20231012RequestDict](amazon_deadline_cloud/models/farms_members20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssociateMemberToFarmErrorBody](amazon_deadline_cloud/errors/associate_member_to_farm_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_member_to_fleet(farm_id: str, fleet_id: str, principal_id: str, *, body: FarmsFleetsMembersPrincipalId20231012Request | FarmsFleetsMembersPrincipalId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a fleet membership level to a member.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.associate_member_to_fleet(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToFleetErrorBody
```

**Async**

```python
try:
    response = await async_client.members.associate_member_to_fleet(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the fleet to associate with the member. |
| <code>fleet_id</code> | <code>str</code> | The ID of the fleet to associate with a member. |
| <code>principal_id</code> | <code>str</code> | The member's principal ID to associate with a fleet. |
| <code>body</code> | <code>[FarmsFleetsMembersPrincipalId20231012Request](amazon_deadline_cloud/models/farms_fleets_members_principal_id20231012_request.py) \| [FarmsFleetsMembersPrincipalId20231012RequestDict](amazon_deadline_cloud/models/farms_fleets_members_principal_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssociateMemberToFleetErrorBody](amazon_deadline_cloud/errors/associate_member_to_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_member_to_job(farm_id: str, queue_id: str, job_id: str, principal_id: str, *, body: FarmsQueuesJobsJobIdMembersPrincipalId20231012Request | FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a job membership level to a member

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.associate_member_to_job(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToJobErrorBody
```

**Async**

```python
try:
    response = await async_client.members.associate_member_to_job(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the job to associate with the member. |
| <code>queue_id</code> | <code>str</code> | The queue ID to associate to the member. |
| <code>job_id</code> | <code>str</code> | The job ID to associate with the member. |
| <code>principal_id</code> | <code>str</code> | The member's principal ID to associate with the job. |
| <code>body</code> | <code>[FarmsQueuesJobsJobIdMembersPrincipalId20231012Request](amazon_deadline_cloud/models/farms_queues_jobs_job_id_members_principal_id20231012_request.py) \| [FarmsQueuesJobsJobIdMembersPrincipalId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs_job_id_members_principal_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssociateMemberToJobErrorBody](amazon_deadline_cloud/errors/associate_member_to_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_member_to_queue(farm_id: str, queue_id: str, principal_id: str, *, body: FarmsQueuesMembersPrincipalId20231012Request | FarmsQueuesMembersPrincipalId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a queue membership level to a member

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.associate_member_to_queue(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.members.associate_member_to_queue(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberToQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the queue to associate with the member. |
| <code>queue_id</code> | <code>str</code> | The ID of the queue to associate to the member. |
| <code>principal_id</code> | <code>str</code> | The member's principal ID to associate with the queue. |
| <code>body</code> | <code>[FarmsQueuesMembersPrincipalId20231012Request](amazon_deadline_cloud/models/farms_queues_members_principal_id20231012_request.py) \| [FarmsQueuesMembersPrincipalId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_members_principal_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssociateMemberToQueueErrorBody](amazon_deadline_cloud/errors/associate_member_to_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_member_from_farm(farm_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a member from a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.disassociate_member_from_farm("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromFarmErrorBody
```

**Async**

```python
try:
    response = await async_client.members.disassociate_member_from_farm("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromFarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to disassociate from the member. |
| <code>principal_id</code> | <code>str</code> | A member's principal ID to disassociate from a farm. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DisassociateMemberFromFarmErrorBody](amazon_deadline_cloud/errors/disassociate_member_from_farm_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_member_from_fleet(farm_id: str, fleet_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a member from a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.disassociate_member_from_fleet(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromFleetErrorBody
```

**Async**

```python
try:
    response = await async_client.members.disassociate_member_from_fleet(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the fleet to disassociate a member from. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the fleet to from which to disassociate a member. |
| <code>principal_id</code> | <code>str</code> | A member's principal ID to disassociate from a fleet. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DisassociateMemberFromFleetErrorBody](amazon_deadline_cloud/errors/disassociate_member_from_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_member_from_job(farm_id: str, queue_id: str, job_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a member from a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.disassociate_member_from_job(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromJobErrorBody
```

**Async**

```python
try:
    response = await async_client.members.disassociate_member_from_job(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the job to disassociate from the member. |
| <code>queue_id</code> | <code>str</code> | The queue ID connected to a job for which you're disassociating a member. |
| <code>job_id</code> | <code>str</code> | The job ID to disassociate from a member in a job. |
| <code>principal_id</code> | <code>str</code> | A member's principal ID to disassociate from a job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DisassociateMemberFromJobErrorBody](amazon_deadline_cloud/errors/disassociate_member_from_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_member_from_queue(farm_id: str, queue_id: str, principal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a member from a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.disassociate_member_from_queue(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.members.disassociate_member_from_queue(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberFromQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the queue to disassociate from a member. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the queue in which you're disassociating from a member. |
| <code>principal_id</code> | <code>str</code> | A member's principal ID to disassociate from a queue. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DisassociateMemberFromQueueErrorBody](amazon_deadline_cloud/errors/disassociate_member_from_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_farm_members(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFarmMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the members of a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.list_farm_members("some example string")
    # TODO: Handle 'response' of type ListFarmMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFarmMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_farm_members("some example string")
    # TODO: Handle 'response' of type ListFarmMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFarmMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListFarmMembersResponse](amazon_deadline_cloud/models/list_farm_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListFarmMembersErrorBody](amazon_deadline_cloud/errors/list_farm_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fleet_members(farm_id: str, fleet_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFleetMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists fleet members.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.list_fleet_members("some example string", "some example string")
    # TODO: Handle 'response' of type ListFleetMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_fleet_members("some example string", "some example string")
    # TODO: Handle 'response' of type ListFleetMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the fleet. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID to include on the list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListFleetMembersResponse](amazon_deadline_cloud/models/list_fleet_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListFleetMembersErrorBody](amazon_deadline_cloud/errors/list_fleet_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_members(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists members on a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.list_job_members("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type ListJobMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_job_members(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListJobMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the job to list. |
| <code>queue_id</code> | <code>str</code> | The queue ID to include on the list. |
| <code>job_id</code> | <code>str</code> | The job ID to include on the list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobMembersResponse](amazon_deadline_cloud/models/list_job_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListJobMembersErrorBody](amazon_deadline_cloud/errors/list_job_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_queue_members(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListQueueMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the members in a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.list_queue_members("some example string", "some example string")
    # TODO: Handle 'response' of type ListQueueMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_queue_members("some example string", "some example string")
    # TODO: Handle 'response' of type ListQueueMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the queue. |
| <code>queue_id</code> | <code>str</code> | The queue ID to include on the list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListQueueMembersResponse](amazon_deadline_cloud/models/list_queue_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListQueueMembersErrorBody](amazon_deadline_cloud/errors/list_queue_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MeteredProducts

> Source: [MeteredProducts](amazon_deadline_cloud/apis/metered_products.py)

<details>
<summary><code>def delete_metered_product(license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a metered product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metered_products.delete_metered_product("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMeteredProductErrorBody
```

**Async**

```python
try:
    response = await async_client.metered_products.delete_metered_product("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMeteredProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>license_endpoint_id</code> | <code>str</code> | The ID of the license endpoint from which to remove the metered product. |
| <code>product_id</code> | <code>str</code> | The product ID to remove from the license endpoint. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteMeteredProductErrorBody](amazon_deadline_cloud/errors/delete_metered_product_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_available_metered_products(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAvailableMeteredProductsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of the available metered products.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metered_products.list_available_metered_products()
    # TODO: Handle 'response' of type ListAvailableMeteredProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAvailableMeteredProductsErrorBody
```

**Async**

```python
try:
    response = await async_client.metered_products.list_available_metered_products()
    # TODO: Handle 'response' of type ListAvailableMeteredProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAvailableMeteredProductsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAvailableMeteredProductsResponse](amazon_deadline_cloud/models/list_available_metered_products_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListAvailableMeteredProductsErrorBody](amazon_deadline_cloud/errors/list_available_metered_products_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_metered_products(license_endpoint_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMeteredProductsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists metered products.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metered_products.list_metered_products("some example string")
    # TODO: Handle 'response' of type ListMeteredProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMeteredProductsErrorBody
```

**Async**

```python
try:
    response = await async_client.metered_products.list_metered_products("some example string")
    # TODO: Handle 'response' of type ListMeteredProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMeteredProductsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>license_endpoint_id</code> | <code>str</code> | The license endpoint ID to include on the list of metered products. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMeteredProductsResponse](amazon_deadline_cloud/models/list_metered_products_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListMeteredProductsErrorBody](amazon_deadline_cloud/errors/list_metered_products_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metered_product(license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a metered product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metered_products.put_metered_product("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutMeteredProductErrorBody
```

**Async**

```python
try:
    response = await async_client.metered_products.put_metered_product("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutMeteredProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>license_endpoint_id</code> | <code>str</code> | The license endpoint ID to add to the metered product. |
| <code>product_id</code> | <code>str</code> | The product ID to add to the metered product. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[PutMeteredProductErrorBody](amazon_deadline_cloud/errors/put_metered_product_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Monitors

> Source: [Monitors](amazon_deadline_cloud/apis/monitors.py)

<details>
<summary><code>def create_monitor(*, x_amz_client_token: str | None = None, body: Monitors20231012Request | Monitors20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Web Services Deadline Cloud monitor that you can use to view your farms, queues, and fleets. After you submit a job, you can track the progress of the tasks and steps that make up the job, and then download the job's results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitors.create_monitor()
    # TODO: Handle 'response' of type CreateMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMonitorErrorBody
```

**Async**

```python
try:
    response = await async_client.monitors.create_monitor()
    # TODO: Handle 'response' of type CreateMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[Monitors20231012Request](amazon_deadline_cloud/models/monitors20231012_request.py) \| [Monitors20231012RequestDict](amazon_deadline_cloud/models/monitors20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateMonitorResponse](amazon_deadline_cloud/models/create_monitor_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateMonitorErrorBody](amazon_deadline_cloud/errors/create_monitor_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_deadline_cloud/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_monitor(monitor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a Deadline Cloud monitor. After you delete a monitor, you can create a new one and attach farms to the monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitors.delete_monitor("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMonitorErrorBody
```

**Async**

```python
try:
    response = await async_client.monitors.delete_monitor("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>str</code> | The unique identifier of the monitor to delete. This ID is returned by the CreateMonitor operation, and is included in the response to the GetMonitor operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteMonitorErrorBody](amazon_deadline_cloud/errors/delete_monitor_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_monitor(monitor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitors.get_monitor("some example string")
    # TODO: Handle 'response' of type GetMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMonitorErrorBody
```

**Async**

```python
try:
    response = await async_client.monitors.get_monitor("some example string")
    # TODO: Handle 'response' of type GetMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>str</code> | The unique identifier for the monitor. This ID is returned by the CreateMonitor operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMonitorResponse](amazon_deadline_cloud/models/get_monitor_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetMonitorErrorBody](amazon_deadline_cloud/errors/get_monitor_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_monitors(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMonitorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of your monitors in Deadline Cloud.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitors.list_monitors()
    # TODO: Handle 'response' of type ListMonitorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMonitorsErrorBody
```

**Async**

```python
try:
    response = await async_client.monitors.list_monitors()
    # TODO: Handle 'response' of type ListMonitorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMonitorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMonitorsResponse](amazon_deadline_cloud/models/list_monitors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListMonitorsErrorBody](amazon_deadline_cloud/errors/list_monitors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_monitor(monitor_id: str, *, body: Monitors20231012RequestUpdateMonitor | Monitors20231012RequestUpdateMonitorDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings for a Deadline Cloud monitor. You can modify one or all of the settings when you call UpdateMonitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitors.update_monitor("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMonitorErrorBody
```

**Async**

```python
try:
    response = await async_client.monitors.update_monitor("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>str</code> | The unique identifier of the monitor to update. |
| <code>body</code> | <code>[Monitors20231012RequestUpdateMonitor](amazon_deadline_cloud/models/monitors20231012_request_update_monitor.py) \| [Monitors20231012RequestUpdateMonitorDict](amazon_deadline_cloud/models/monitors20231012_request_update_monitor.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateMonitorErrorBody](amazon_deadline_cloud/errors/update_monitor_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_deadline_cloud/apis/operations.py)

<details>
<summary><code>def assume_fleet_role_for_read(farm_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AssumeFleetRoleForReadResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Amazon Web Services credentials from the fleet role. The IAM permissions of the credentials are scoped down to have read-only access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.assume_fleet_role_for_read("some example string", "some example string")
    # TODO: Handle 'response' of type AssumeFleetRoleForReadResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeFleetRoleForReadErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.assume_fleet_role_for_read("some example string", "some example string")
    # TODO: Handle 'response' of type AssumeFleetRoleForReadResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeFleetRoleForReadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the fleet's farm. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssumeFleetRoleForReadResponse](amazon_deadline_cloud/models/assume_fleet_role_for_read_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssumeFleetRoleForReadErrorBody](amazon_deadline_cloud/errors/assume_fleet_role_for_read_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_fleet_role_for_worker(farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AssumeFleetRoleForWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get credentials from the fleet role for a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.assume_fleet_role_for_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssumeFleetRoleForWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeFleetRoleForWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.assume_fleet_role_for_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssumeFleetRoleForWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeFleetRoleForWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the fleet's farm. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID that contains the worker. |
| <code>worker_id</code> | <code>str</code> | The ID of the worker assuming the fleet role. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssumeFleetRoleForWorkerResponse](amazon_deadline_cloud/models/assume_fleet_role_for_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssumeFleetRoleForWorkerErrorBody](amazon_deadline_cloud/errors/assume_fleet_role_for_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_queue_role_for_read(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AssumeQueueRoleForReadResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets Amazon Web Services credentials from the queue role. The IAM permissions of the credentials are scoped down to have read-only access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.assume_queue_role_for_read("some example string", "some example string")
    # TODO: Handle 'response' of type AssumeQueueRoleForReadResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeQueueRoleForReadErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.assume_queue_role_for_read("some example string", "some example string")
    # TODO: Handle 'response' of type AssumeQueueRoleForReadResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeQueueRoleForReadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm containing the queue. |
| <code>queue_id</code> | <code>str</code> | The queue ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssumeQueueRoleForReadResponse](amazon_deadline_cloud/models/assume_queue_role_for_read_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssumeQueueRoleForReadErrorBody](amazon_deadline_cloud/errors/assume_queue_role_for_read_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_queue_role_for_user(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AssumeQueueRoleForUserResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows a user to assume a role for a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.assume_queue_role_for_user("some example string", "some example string")
    # TODO: Handle 'response' of type AssumeQueueRoleForUserResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeQueueRoleForUserErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.assume_queue_role_for_user("some example string", "some example string")
    # TODO: Handle 'response' of type AssumeQueueRoleForUserResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeQueueRoleForUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the queue that the user assumes the role for. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the queue that the user assumes the role for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssumeQueueRoleForUserResponse](amazon_deadline_cloud/models/assume_queue_role_for_user_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssumeQueueRoleForUserErrorBody](amazon_deadline_cloud/errors/assume_queue_role_for_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_queue_role_for_worker(farm_id: str, fleet_id: str, worker_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AssumeQueueRoleForWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows a worker to assume a queue role.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.assume_queue_role_for_worker(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssumeQueueRoleForWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeQueueRoleForWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.assume_queue_role_for_worker(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssumeQueueRoleForWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssumeQueueRoleForWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the worker assuming the queue role. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the worker assuming the queue role. |
| <code>worker_id</code> | <code>str</code> | The worker ID of the worker assuming the queue role. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the worker assuming the queue role. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssumeQueueRoleForWorkerResponse](amazon_deadline_cloud/models/assume_queue_role_for_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[AssumeQueueRoleForWorkerErrorBody](amazon_deadline_cloud/errors/assume_queue_role_for_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_job(*, body: BatchGetJob20231012Request | BatchGetJob20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple jobs in a single request. This is a batch version of the GetJob API. The result of getting each job is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_job(
        body=BatchGetJob20231012Request(
            identifiers=[
                BatchGetJobIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                ),
                BatchGetJobIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetJobErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_job(
        body=BatchGetJob20231012Request(
            identifiers=[
                BatchGetJobIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                ),
                BatchGetJobIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetJob20231012Request](amazon_deadline_cloud/models/batch_get_job20231012_request.py) \| [BatchGetJob20231012RequestDict](amazon_deadline_cloud/models/batch_get_job20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetJobResponse](amazon_deadline_cloud/models/batch_get_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetJobErrorBody](amazon_deadline_cloud/errors/batch_get_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_job_entity(farm_id: str, fleet_id: str, worker_id: str, *, body: FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request | FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetJobEntityResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get batched job details for a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_job_entity(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type BatchGetJobEntityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetJobEntityErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_job_entity(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type BatchGetJobEntityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetJobEntityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the worker that's fetching job details. The worker must have an assignment on a job to fetch job details. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the worker that's fetching job details. The worker must have an assignment on a job to fetch job details. |
| <code>worker_id</code> | <code>str</code> | The worker ID of the worker containing the job details to get. |
| <code>body</code> | <code>[FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012Request](amazon_deadline_cloud/models/farms_fleets_workers_worker_id_batch_get_job_entity20231012_request.py) \| [FarmsFleetsWorkersWorkerIdBatchGetJobEntity20231012RequestDict](amazon_deadline_cloud/models/farms_fleets_workers_worker_id_batch_get_job_entity20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetJobEntityResponse](amazon_deadline_cloud/models/batch_get_job_entity_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetJobEntityErrorBody](amazon_deadline_cloud/errors/batch_get_job_entity_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_session(*, body: BatchGetSession20231012Request | BatchGetSession20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetSessionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple sessions in a single request. This is a batch version of the GetSession API. The result of getting each session is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_session(
        body=BatchGetSession20231012Request(
            identifiers=[
                BatchGetSessionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_id="session-1234567890abcdef1234567890abcdef",
                ),
                BatchGetSessionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_id="session-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_session(
        body=BatchGetSession20231012Request(
            identifiers=[
                BatchGetSessionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_id="session-1234567890abcdef1234567890abcdef",
                ),
                BatchGetSessionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_id="session-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetSession20231012Request](amazon_deadline_cloud/models/batch_get_session20231012_request.py) \| [BatchGetSession20231012RequestDict](amazon_deadline_cloud/models/batch_get_session20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetSessionResponse](amazon_deadline_cloud/models/batch_get_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetSessionErrorBody](amazon_deadline_cloud/errors/batch_get_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_session_action(*, body: BatchGetSessionAction20231012Request | BatchGetSessionAction20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetSessionActionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple session actions in a single request. This is a batch version of the GetSessionAction API. The result of getting each session action is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_session_action(
        body=BatchGetSessionAction20231012Request(
            identifiers=[
                BatchGetSessionActionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_action_id="sessionaction-1234567890abcdef1234567890abcdef-0",
                ),
                BatchGetSessionActionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_action_id="sessionaction-1234567890abcdef1234567890abcdef-1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetSessionActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSessionActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_session_action(
        body=BatchGetSessionAction20231012Request(
            identifiers=[
                BatchGetSessionActionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_action_id="sessionaction-1234567890abcdef1234567890abcdef-0",
                ),
                BatchGetSessionActionIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    session_action_id="sessionaction-1234567890abcdef1234567890abcdef-1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetSessionActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSessionActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetSessionAction20231012Request](amazon_deadline_cloud/models/batch_get_session_action20231012_request.py) \| [BatchGetSessionAction20231012RequestDict](amazon_deadline_cloud/models/batch_get_session_action20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetSessionActionResponse](amazon_deadline_cloud/models/batch_get_session_action_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetSessionActionErrorBody](amazon_deadline_cloud/errors/batch_get_session_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_step(*, body: BatchGetStep20231012Request | BatchGetStep20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetStepResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple steps in a single request. This is a batch version of the GetStep API. The result of getting each step is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_step(
        body=BatchGetStep20231012Request(
            identifiers=[
                BatchGetStepIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                ),
                BatchGetStepIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetStepResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetStepErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_step(
        body=BatchGetStep20231012Request(
            identifiers=[
                BatchGetStepIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                ),
                BatchGetStepIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetStepResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetStepErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetStep20231012Request](amazon_deadline_cloud/models/batch_get_step20231012_request.py) \| [BatchGetStep20231012RequestDict](amazon_deadline_cloud/models/batch_get_step20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetStepResponse](amazon_deadline_cloud/models/batch_get_step_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetStepErrorBody](amazon_deadline_cloud/errors/batch_get_step_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_task(*, body: BatchGetTask20231012Request | BatchGetTask20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetTaskResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple tasks in a single request. This is a batch version of the GetTask API. The result of getting each task is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_task(
        body=BatchGetTask20231012Request(
            identifiers=[
                BatchGetTaskIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-0",
                ),
                BatchGetTaskIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_task(
        body=BatchGetTask20231012Request(
            identifiers=[
                BatchGetTaskIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-0",
                ),
                BatchGetTaskIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetTask20231012Request](amazon_deadline_cloud/models/batch_get_task20231012_request.py) \| [BatchGetTask20231012RequestDict](amazon_deadline_cloud/models/batch_get_task20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetTaskResponse](amazon_deadline_cloud/models/batch_get_task_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetTaskErrorBody](amazon_deadline_cloud/errors/batch_get_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_worker(*, body: BatchGetWorker20231012Request | BatchGetWorker20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple workers in a single request. This is a batch version of the GetWorker API. The result of getting each worker is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_worker(
        body=BatchGetWorker20231012Request(
            identifiers=[
                BatchGetWorkerIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    fleet_id="fleet-1234567890abcdef1234567890abcdef",
                    worker_id="worker-1234567890abcdef1234567890abcdef",
                ),
                BatchGetWorkerIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    fleet_id="fleet-1234567890abcdef1234567890abcdef",
                    worker_id="worker-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_worker(
        body=BatchGetWorker20231012Request(
            identifiers=[
                BatchGetWorkerIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    fleet_id="fleet-1234567890abcdef1234567890abcdef",
                    worker_id="worker-1234567890abcdef1234567890abcdef",
                ),
                BatchGetWorkerIdentifier(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    fleet_id="fleet-1234567890abcdef1234567890abcdef",
                    worker_id="worker-234567890abcdef1234567890abcdef1",
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetWorker20231012Request](amazon_deadline_cloud/models/batch_get_worker20231012_request.py) \| [BatchGetWorker20231012RequestDict](amazon_deadline_cloud/models/batch_get_worker20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetWorkerResponse](amazon_deadline_cloud/models/batch_get_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchGetWorkerErrorBody](amazon_deadline_cloud/errors/batch_get_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_job(*, x_amz_client_token: str | None = None, body: BatchUpdateJob20231012Request | BatchUpdateJob20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchUpdateJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates multiple jobs in a single request. This is a batch version of the UpdateJob API. The result of updating each job is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200. When you change the status of a job to ARCHIVED, the job can't be scheduled or archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be recovered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_update_job(
        body=BatchUpdateJob20231012Request(
            jobs=[
                BatchUpdateJobItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    target_task_run_status=TargetTaskRunStatusBatchUpdateJobItem.FAILED,
                ),
                BatchUpdateJobItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-234567890abcdef1234567890abcdef1",
                    target_task_run_status=TargetTaskRunStatusBatchUpdateJobItem.FAILED,
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchUpdateJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateJobErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_update_job(
        body=BatchUpdateJob20231012Request(
            jobs=[
                BatchUpdateJobItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    target_task_run_status=TargetTaskRunStatusBatchUpdateJobItem.FAILED,
                ),
                BatchUpdateJobItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-234567890abcdef1234567890abcdef1",
                    target_task_run_status=TargetTaskRunStatusBatchUpdateJobItem.FAILED,
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchUpdateJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[BatchUpdateJob20231012Request](amazon_deadline_cloud/models/batch_update_job20231012_request.py) \| [BatchUpdateJob20231012RequestDict](amazon_deadline_cloud/models/batch_update_job20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchUpdateJobResponse](amazon_deadline_cloud/models/batch_update_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchUpdateJobErrorBody](amazon_deadline_cloud/errors/batch_update_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_task(*, x_amz_client_token: str | None = None, body: BatchUpdateTask20231012Request | BatchUpdateTask20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchUpdateTaskResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates multiple tasks in a single request. This is a batch version of the UpdateTask API. The result of updating each task is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_update_task(
        body=BatchUpdateTask20231012Request(
            tasks=[
                BatchUpdateTaskItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-0",
                    target_run_status=TargetRunStatus.FAILED,
                ),
                BatchUpdateTaskItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-1",
                    target_run_status=TargetRunStatus.FAILED,
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchUpdateTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_update_task(
        body=BatchUpdateTask20231012Request(
            tasks=[
                BatchUpdateTaskItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-0",
                    target_run_status=TargetRunStatus.FAILED,
                ),
                BatchUpdateTaskItem(
                    farm_id="farm-1234567890abcdef1234567890abcdef",
                    queue_id="queue-1234567890abcdef1234567890abcdef",
                    job_id="job-1234567890abcdef1234567890abcdef",
                    step_id="step-1234567890abcdef1234567890abcdef",
                    task_id="task-1234567890abcdef1234567890abcdef-1",
                    target_run_status=TargetRunStatus.FAILED,
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchUpdateTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[BatchUpdateTask20231012Request](amazon_deadline_cloud/models/batch_update_task20231012_request.py) \| [BatchUpdateTask20231012RequestDict](amazon_deadline_cloud/models/batch_update_task20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchUpdateTaskResponse](amazon_deadline_cloud/models/batch_update_task_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[BatchUpdateTaskErrorBody](amazon_deadline_cloud/errors/batch_update_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_job_template(farm_id: str, queue_id: str, job_id: str, *, body: FarmsQueuesJobsJobIdTemplate20231012Request | FarmsQueuesJobsJobIdTemplate20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CopyJobTemplateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies a job template to an Amazon S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.copy_job_template("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type CopyJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyJobTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.copy_job_template(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CopyJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to copy. |
| <code>queue_id</code> | <code>str</code> | The queue ID to copy. |
| <code>job_id</code> | <code>str</code> | The job ID to copy. |
| <code>body</code> | <code>[FarmsQueuesJobsJobIdTemplate20231012Request](amazon_deadline_cloud/models/farms_queues_jobs_job_id_template20231012_request.py) \| [FarmsQueuesJobsJobIdTemplate20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs_job_id_template20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CopyJobTemplateResponse](amazon_deadline_cloud/models/copy_job_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CopyJobTemplateErrorBody](amazon_deadline_cloud/errors/copy_job_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_monitor_settings(monitor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMonitorSettingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the settings for a Deadline Cloud monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_monitor_settings("some example string")
    # TODO: Handle 'response' of type GetMonitorSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMonitorSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_monitor_settings("some example string")
    # TODO: Handle 'response' of type GetMonitorSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMonitorSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>str</code> | The unique identifier of the monitor. This ID is returned by the CreateMonitor operation, and is included in the response to the ListMonitors operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMonitorSettingsResponse](amazon_deadline_cloud/models/get_monitor_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetMonitorSettingsErrorBody](amazon_deadline_cloud/errors/get_monitor_settings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_action(farm_id: str, queue_id: str, job_id: str, session_action_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSessionActionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a session action for the job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_session_action(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_session_action(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the session action. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the session action. |
| <code>job_id</code> | <code>str</code> | The job ID for the session. |
| <code>session_action_id</code> | <code>str</code> | The session action ID for the session. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSessionActionResponse](amazon_deadline_cloud/models/get_session_action_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetSessionActionErrorBody](amazon_deadline_cloud/errors/get_session_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sessions_statistics_aggregation(farm_id: str, aggregation_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetSessionsStatisticsAggregationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a set of statistics for queues or farms. Before you can call the GetSessionStatisticsAggregation operation, you must first call the StartSessionsStatisticsAggregation operation. Statistics are available for 1 hour after you call the StartSessionsStatisticsAggregation operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_sessions_statistics_aggregation("some example string", "some example string")
    # TODO: Handle 'response' of type GetSessionsStatisticsAggregationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionsStatisticsAggregationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_sessions_statistics_aggregation(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionsStatisticsAggregationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionsStatisticsAggregationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The identifier of the farm to include in the statistics. This should be the same as the farm ID used in the call to the StartSessionsStatisticsAggregation operation. |
| <code>aggregation_id</code> | <code>str</code> | The identifier returned by the StartSessionsStatisticsAggregation operation that identifies the aggregated statistics. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSessionsStatisticsAggregationResponse](amazon_deadline_cloud/models/get_sessions_statistics_aggregation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetSessionsStatisticsAggregationErrorBody](amazon_deadline_cloud/errors/get_sessions_statistics_aggregation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_parameter_definitions(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobParameterDefinitionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists parameter definitions of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_job_parameter_definitions(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListJobParameterDefinitionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobParameterDefinitionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_job_parameter_definitions(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListJobParameterDefinitionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobParameterDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the job to list. |
| <code>queue_id</code> | <code>str</code> | The queue ID to include on the list. |
| <code>job_id</code> | <code>str</code> | The job ID to include on the list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobParameterDefinitionsResponse](amazon_deadline_cloud/models/list_job_parameter_definitions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListJobParameterDefinitionsErrorBody](amazon_deadline_cloud/errors/list_job_parameter_definitions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_memberships(principal_id: str, *, next_token: str | None = None, max_results: int | None = None, identity_store_id: str | None = None, identity_center_region: str | None = None, resource_types: list[ResourceTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembershipsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Deadline Cloud resource memberships associated with a specified IAM Identity Center principal, optionally filtered by the requested resource types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_memberships("some example string")
    # TODO: Handle 'response' of type ListMembershipsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembershipsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_memberships("some example string")
    # TODO: Handle 'response' of type ListMembershipsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>principal_id</code> | <code>str</code> | The ID of the IAM Identity Center principal whose Deadline Cloud resource memberships you want to list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>identity_store_id</code> | <code>str \| None</code> | The identity store ID that contains the principal. This parameter is required for callers that do not use a monitor session.<br>**Default**: <code>None</code> |
| <code>identity_center_region</code> | <code>str \| None</code> | The Region of the IAM Identity Center instance. If not provided, the service defaults to the Amazon Web Services Region in which you make the request.<br>**Default**: <code>None</code> |
| <code>resource_types</code> | <code>list&#91;[ResourceTypeOrStr](amazon_deadline_cloud/models/enums/resource_type.py)&#93; \| None</code> | The resource types to include when listing the principal's memberships. If not specified, memberships for all supported resource types are returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMembershipsResponse](amazon_deadline_cloud/models/list_memberships_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListMembershipsErrorBody](amazon_deadline_cloud/errors/list_memberships_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_session_actions(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, session_id: str | None = None, task_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSessionActionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists session actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_session_actions(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListSessionActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionActionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_session_actions(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListSessionActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the session actions list. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the session actions list. |
| <code>job_id</code> | <code>str</code> | The job ID for the session actions list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>session_id</code> | <code>str \| None</code> | The session ID to include on the sessions action list.<br>**Default**: <code>None</code> |
| <code>task_id</code> | <code>str \| None</code> | The task ID for the session actions list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSessionActionsResponse](amazon_deadline_cloud/models/list_session_actions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListSessionActionsErrorBody](amazon_deadline_cloud/errors/list_session_actions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_step_consumers(farm_id: str, queue_id: str, job_id: str, step_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStepConsumersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists step consumers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_step_consumers(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListStepConsumersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepConsumersErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_step_consumers(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListStepConsumersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepConsumersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the list of step consumers. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the step consumer. |
| <code>job_id</code> | <code>str</code> | The job ID for the step consumer. |
| <code>step_id</code> | <code>str</code> | The step ID to include on the list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListStepConsumersResponse](amazon_deadline_cloud/models/list_step_consumers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListStepConsumersErrorBody](amazon_deadline_cloud/errors/list_step_consumers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_step_dependencies(farm_id: str, queue_id: str, job_id: str, step_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStepDependenciesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the dependencies for a step.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_step_dependencies(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListStepDependenciesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepDependenciesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_step_dependencies(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListStepDependenciesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepDependenciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the step dependencies list. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the step dependencies list. |
| <code>job_id</code> | <code>str</code> | The job ID for the step dependencies list. |
| <code>step_id</code> | <code>str</code> | The step ID to include on the list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListStepDependenciesResponse](amazon_deadline_cloud/models/list_step_dependencies_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListStepDependenciesErrorBody](amazon_deadline_cloud/errors/list_step_dependencies_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_sessions_statistics_aggregation(farm_id: str, *, body: FarmsSessionsStatisticsAggregation20231012Request | FarmsSessionsStatisticsAggregation20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartSessionsStatisticsAggregationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous request for getting aggregated statistics about queues and farms. Get the statistics using the GetSessionsStatisticsAggregation operation. You can only have one running aggregation for your Deadline Cloud farm. Call the GetSessionsStatisticsAggregation operation and check the status field to see if an aggregation is running. Statistics are available for 1 hour after you call the StartSessionsStatisticsAggregation operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_sessions_statistics_aggregation("some example string")
    # TODO: Handle 'response' of type StartSessionsStatisticsAggregationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionsStatisticsAggregationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_sessions_statistics_aggregation("some example string")
    # TODO: Handle 'response' of type StartSessionsStatisticsAggregationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionsStatisticsAggregationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The identifier of the farm that contains queues or fleets to return statistics for. |
| <code>body</code> | <code>[FarmsSessionsStatisticsAggregation20231012Request](amazon_deadline_cloud/models/farms_sessions_statistics_aggregation20231012_request.py) \| [FarmsSessionsStatisticsAggregation20231012RequestDict](amazon_deadline_cloud/models/farms_sessions_statistics_aggregation20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartSessionsStatisticsAggregationResponse](amazon_deadline_cloud/models/start_sessions_statistics_aggregation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[StartSessionsStatisticsAggregationErrorBody](amazon_deadline_cloud/errors/start_sessions_statistics_aggregation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_monitor_settings(monitor_id: str, *, body: MonitorsSettings20231012Request | MonitorsSettings20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the settings for a Deadline Cloud monitor. Keys present in the request are upserted; keys absent are left unchanged. Send an empty string value to delete a key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_monitor_settings(
        "some example string",
        body=MonitorsSettings20231012Request(
            settings={
                "idcApplicationArn": "arn:aws:sso::123456789012:application/ins-1234567890abcdef/apl-1234567890abcdef",
            },
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMonitorSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_monitor_settings(
        "some example string",
        body=MonitorsSettings20231012Request(
            settings={
                "idcApplicationArn": "arn:aws:sso::123456789012:application/ins-1234567890abcdef/apl-1234567890abcdef",
            },
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMonitorSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>str</code> | The unique identifier of the monitor to update settings for. |
| <code>body</code> | <code>[MonitorsSettings20231012Request](amazon_deadline_cloud/models/monitors_settings20231012_request.py) \| [MonitorsSettings20231012RequestDict](amazon_deadline_cloud/models/monitors_settings20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateMonitorSettingsErrorBody](amazon_deadline_cloud/errors/update_monitor_settings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_worker_schedule(farm_id: str, fleet_id: str, worker_id: str, *, body: FarmsFleetsWorkersWorkerIdSchedule20231012Request | FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateWorkerScheduleResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the schedule for a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_worker_schedule(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateWorkerScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWorkerScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_worker_schedule(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateWorkerScheduleResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWorkerScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID to update. |
| <code>worker_id</code> | <code>str</code> | The worker ID to update. |
| <code>body</code> | <code>[FarmsFleetsWorkersWorkerIdSchedule20231012Request](amazon_deadline_cloud/models/farms_fleets_workers_worker_id_schedule20231012_request.py) \| [FarmsFleetsWorkersWorkerIdSchedule20231012RequestDict](amazon_deadline_cloud/models/farms_fleets_workers_worker_id_schedule20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateWorkerScheduleResponse](amazon_deadline_cloud/models/update_worker_schedule_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateWorkerScheduleErrorBody](amazon_deadline_cloud/errors/update_worker_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QueueFleetAssociations

> Source: [QueueFleetAssociations](amazon_deadline_cloud/apis/queue_fleet_associations.py)

<details>
<summary><code>def create_queue_fleet_association(farm_id: str, *, body: FarmsQueueFleetAssociations20231012Request | FarmsQueueFleetAssociations20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an association between a queue and a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_fleet_associations.create_queue_fleet_association("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueFleetAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_fleet_associations.create_queue_fleet_association("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueFleetAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The ID of the farm that the queue and fleet belong to. |
| <code>body</code> | <code>[FarmsQueueFleetAssociations20231012Request](amazon_deadline_cloud/models/farms_queue_fleet_associations20231012_request.py) \| [FarmsQueueFleetAssociations20231012RequestDict](amazon_deadline_cloud/models/farms_queue_fleet_associations20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateQueueFleetAssociationErrorBody](amazon_deadline_cloud/errors/create_queue_fleet_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_queue_fleet_association(farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a queue-fleet association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_fleet_associations.delete_queue_fleet_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueFleetAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_fleet_associations.delete_queue_fleet_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueFleetAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm that holds the queue-fleet association. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the queue-fleet association. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the queue-fleet association. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteQueueFleetAssociationErrorBody](amazon_deadline_cloud/errors/delete_queue_fleet_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_queue_fleet_association(farm_id: str, queue_id: str, fleet_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetQueueFleetAssociationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a queue-fleet association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_fleet_associations.get_queue_fleet_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetQueueFleetAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueFleetAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_fleet_associations.get_queue_fleet_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetQueueFleetAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueFleetAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm that contains the queue-fleet association. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the queue-fleet association. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID for the queue-fleet association. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetQueueFleetAssociationResponse](amazon_deadline_cloud/models/get_queue_fleet_association_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetQueueFleetAssociationErrorBody](amazon_deadline_cloud/errors/get_queue_fleet_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_queue_fleet_associations(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, queue_id: str | None = None, fleet_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListQueueFleetAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists queue-fleet associations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_fleet_associations.list_queue_fleet_associations("some example string")
    # TODO: Handle 'response' of type ListQueueFleetAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueFleetAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_fleet_associations.list_queue_fleet_associations("some example string")
    # TODO: Handle 'response' of type ListQueueFleetAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueFleetAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the queue-fleet association list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>queue_id</code> | <code>str \| None</code> | The queue ID for the queue-fleet association list.<br>**Default**: <code>None</code> |
| <code>fleet_id</code> | <code>str \| None</code> | The fleet ID for the queue-fleet association list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListQueueFleetAssociationsResponse](amazon_deadline_cloud/models/list_queue_fleet_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListQueueFleetAssociationsErrorBody](amazon_deadline_cloud/errors/list_queue_fleet_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_queue_fleet_association(farm_id: str, queue_id: str, fleet_id: str, *, body: FarmsQueueFleetAssociationsFleetId20231012Request | FarmsQueueFleetAssociationsFleetId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a queue-fleet association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_fleet_associations.update_queue_fleet_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueFleetAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_fleet_associations.update_queue_fleet_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueFleetAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>queue_id</code> | <code>str</code> | The queue ID to update. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID to update. |
| <code>body</code> | <code>[FarmsQueueFleetAssociationsFleetId20231012Request](amazon_deadline_cloud/models/farms_queue_fleet_associations_fleet_id20231012_request.py) \| [FarmsQueueFleetAssociationsFleetId20231012RequestDict](amazon_deadline_cloud/models/farms_queue_fleet_associations_fleet_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateQueueFleetAssociationErrorBody](amazon_deadline_cloud/errors/update_queue_fleet_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QueueLimitAssociations

> Source: [QueueLimitAssociations](amazon_deadline_cloud/apis/queue_limit_associations.py)

<details>
<summary><code>def create_queue_limit_association(farm_id: str, *, body: FarmsQueueLimitAssociations20231012Request | FarmsQueueLimitAssociations20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a limit with a particular queue. After the limit is associated, all workers for jobs that specify the limit associated with the queue are subject to the limit. You can't associate two limits with the same amountRequirementName to the same queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_limit_associations.create_queue_limit_association("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueLimitAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_limit_associations.create_queue_limit_association("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueLimitAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the queue and limit to associate. |
| <code>body</code> | <code>[FarmsQueueLimitAssociations20231012Request](amazon_deadline_cloud/models/farms_queue_limit_associations20231012_request.py) \| [FarmsQueueLimitAssociations20231012RequestDict](amazon_deadline_cloud/models/farms_queue_limit_associations20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateQueueLimitAssociationErrorBody](amazon_deadline_cloud/errors/create_queue_limit_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_queue_limit_association(farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between a queue and a limit. You must use the UpdateQueueLimitAssociation operation to set the status to STOP_LIMIT_USAGE_AND_COMPLETE_TASKS or STOP_LIMIT_USAGE_AND_CANCEL_TASKS. The status does not change immediately. Use the GetQueueLimitAssociation operation to see if the status changed to STOPPED before deleting the association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_limit_associations.delete_queue_limit_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueLimitAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_limit_associations.delete_queue_limit_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueLimitAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the queue and limit to disassociate. |
| <code>queue_id</code> | <code>str</code> | The unique identifier of the queue to disassociate. |
| <code>limit_id</code> | <code>str</code> | The unique identifier of the limit to disassociate. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteQueueLimitAssociationErrorBody](amazon_deadline_cloud/errors/delete_queue_limit_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_queue_limit_association(farm_id: str, queue_id: str, limit_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetQueueLimitAssociationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specific association between a queue and a limit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_limit_associations.get_queue_limit_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetQueueLimitAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueLimitAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_limit_associations.get_queue_limit_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetQueueLimitAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueLimitAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the associated queue and limit. |
| <code>queue_id</code> | <code>str</code> | The unique identifier of the queue associated with the limit. |
| <code>limit_id</code> | <code>str</code> | The unique identifier of the limit associated with the queue. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetQueueLimitAssociationResponse](amazon_deadline_cloud/models/get_queue_limit_association_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetQueueLimitAssociationErrorBody](amazon_deadline_cloud/errors/get_queue_limit_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_queue_limit_associations(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, queue_id: str | None = None, limit_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListQueueLimitAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the associations between queues and limits defined in a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_limit_associations.list_queue_limit_associations("some example string")
    # TODO: Handle 'response' of type ListQueueLimitAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueLimitAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_limit_associations.list_queue_limit_associations("some example string")
    # TODO: Handle 'response' of type ListQueueLimitAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueueLimitAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the limits and associations. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of associations to return in each page of results.<br>**Default**: <code>None</code> |
| <code>queue_id</code> | <code>str \| None</code> | Specifies that the operation should return only the queue limit associations for the specified queue. If you specify both the queueId and the limitId, only the specified limit is returned if it exists.<br>**Default**: <code>None</code> |
| <code>limit_id</code> | <code>str \| None</code> | Specifies that the operation should return only the queue limit associations for the specified limit. If you specify both the queueId and the limitId, only the specified limit is returned if it exists.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListQueueLimitAssociationsResponse](amazon_deadline_cloud/models/list_queue_limit_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListQueueLimitAssociationsErrorBody](amazon_deadline_cloud/errors/list_queue_limit_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_queue_limit_association(farm_id: str, queue_id: str, limit_id: str, *, body: FarmsQueueLimitAssociationsLimitId20231012Request | FarmsQueueLimitAssociationsLimitId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of the queue. If you set the status to one of the STOP_LIMIT_USAGE* values, there will be a delay before the status transitions to the STOPPED state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queue_limit_associations.update_queue_limit_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueLimitAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.queue_limit_associations.update_queue_limit_association(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueLimitAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The unique identifier of the farm that contains the associated queues and limits. |
| <code>queue_id</code> | <code>str</code> | The unique identifier of the queue associated to the limit. |
| <code>limit_id</code> | <code>str</code> | The unique identifier of the limit associated to the queue. |
| <code>body</code> | <code>[FarmsQueueLimitAssociationsLimitId20231012Request](amazon_deadline_cloud/models/farms_queue_limit_associations_limit_id20231012_request.py) \| [FarmsQueueLimitAssociationsLimitId20231012RequestDict](amazon_deadline_cloud/models/farms_queue_limit_associations_limit_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateQueueLimitAssociationErrorBody](amazon_deadline_cloud/errors/update_queue_limit_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Queues

> Source: [Queues](amazon_deadline_cloud/apis/queues.py)

<details>
<summary><code>def create_queue(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueues20231012Request | FarmsQueues20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateQueueResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a queue to coordinate the order in which jobs run on a farm. A queue can also specify where to pull resources and indicate where to output completed jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queues.create_queue("some example string")
    # TODO: Handle 'response' of type CreateQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.queues.create_queue("some example string")
    # TODO: Handle 'response' of type CreateQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to connect to the queue. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueues20231012Request](amazon_deadline_cloud/models/farms_queues20231012_request.py) \| [FarmsQueues20231012RequestDict](amazon_deadline_cloud/models/farms_queues20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateQueueResponse](amazon_deadline_cloud/models/create_queue_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateQueueErrorBody](amazon_deadline_cloud/errors/create_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededExceptionAwsDeadlineCloudFleetsApi](amazon_deadline_cloud/models/service_quota_exceeded_exception_aws_deadline_cloud_fleets_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_queue(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a queue. You can't recover the jobs in a queue if you delete the queue. Deleting the queue also deletes the jobs in that queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queues.delete_queue("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.queues.delete_queue("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The ID of the farm from which to remove the queue. |
| <code>queue_id</code> | <code>str</code> | The queue ID of the queue to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteQueueErrorBody](amazon_deadline_cloud/errors/delete_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_queue(farm_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetQueueResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queues.get_queue("some example string", "some example string")
    # TODO: Handle 'response' of type GetQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.queues.get_queue("some example string", "some example string")
    # TODO: Handle 'response' of type GetQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm in the queue. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the queue to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetQueueResponse](amazon_deadline_cloud/models/get_queue_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetQueueErrorBody](amazon_deadline_cloud/errors/get_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_queues(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, principal_id: str | None = None, status: StatusListQueuesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListQueuesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists queues.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queues.list_queues("some example string")
    # TODO: Handle 'response' of type ListQueuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueuesErrorBody
```

**Async**

```python
try:
    response = await async_client.queues.list_queues("some example string")
    # TODO: Handle 'response' of type ListQueuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the queue. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>principal_id</code> | <code>str \| None</code> | The principal IDs to include in the list of queues.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListQueuesOrStr](amazon_deadline_cloud/models/enums/status_list_queues.py) \| None</code> | The status of the queues listed. ACTIVE–The queues are active. SCHEDULING–The queues are scheduling. SCHEDULING_BLOCKED–The queue scheduling is blocked for these queues.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListQueuesResponse](amazon_deadline_cloud/models/list_queues_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListQueuesErrorBody](amazon_deadline_cloud/errors/list_queues_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_queue(farm_id: str, queue_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueues20231012RequestUpdateQueue | FarmsQueues20231012RequestUpdateQueueDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.queues.update_queue("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.queues.update_queue("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update in the queue. |
| <code>queue_id</code> | <code>str</code> | The queue ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The idempotency token to update in the queue.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueues20231012RequestUpdateQueue](amazon_deadline_cloud/models/farms_queues20231012_request_update_queue.py) \| [FarmsQueues20231012RequestUpdateQueueDict](amazon_deadline_cloud/models/farms_queues20231012_request_update_queue.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateQueueErrorBody](amazon_deadline_cloud/errors/update_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Search

> Source: [Search](amazon_deadline_cloud/apis/search.py)

<details>
<summary><code>def search_jobs(farm_id: str, *, body: FarmsSearchJobs20231012Request | FarmsSearchJobs20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SearchJobsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches for jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_jobs("some example string")
    # TODO: Handle 'response' of type SearchJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_jobs("some example string")
    # TODO: Handle 'response' of type SearchJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the job. |
| <code>body</code> | <code>[FarmsSearchJobs20231012Request](amazon_deadline_cloud/models/farms_search_jobs20231012_request.py) \| [FarmsSearchJobs20231012RequestDict](amazon_deadline_cloud/models/farms_search_jobs20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SearchJobsResponse](amazon_deadline_cloud/models/search_jobs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[SearchJobsErrorBody](amazon_deadline_cloud/errors/search_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_steps(farm_id: str, *, body: FarmsSearchSteps20231012Request | FarmsSearchSteps20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SearchStepsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches for steps.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_steps("some example string")
    # TODO: Handle 'response' of type SearchStepsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchStepsErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_steps("some example string")
    # TODO: Handle 'response' of type SearchStepsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to use for the step search. |
| <code>body</code> | <code>[FarmsSearchSteps20231012Request](amazon_deadline_cloud/models/farms_search_steps20231012_request.py) \| [FarmsSearchSteps20231012RequestDict](amazon_deadline_cloud/models/farms_search_steps20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SearchStepsResponse](amazon_deadline_cloud/models/search_steps_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[SearchStepsErrorBody](amazon_deadline_cloud/errors/search_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_tasks(farm_id: str, *, body: FarmsSearchTasks20231012Request | FarmsSearchTasks20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SearchTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches for tasks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_tasks("some example string")
    # TODO: Handle 'response' of type SearchTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchTasksErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_tasks("some example string")
    # TODO: Handle 'response' of type SearchTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the task. |
| <code>body</code> | <code>[FarmsSearchTasks20231012Request](amazon_deadline_cloud/models/farms_search_tasks20231012_request.py) \| [FarmsSearchTasks20231012RequestDict](amazon_deadline_cloud/models/farms_search_tasks20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SearchTasksResponse](amazon_deadline_cloud/models/search_tasks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[SearchTasksErrorBody](amazon_deadline_cloud/errors/search_tasks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_workers(farm_id: str, *, body: FarmsSearchWorkers20231012Request | FarmsSearchWorkers20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SearchWorkersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches for workers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_workers("some example string")
    # TODO: Handle 'response' of type SearchWorkersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchWorkersErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_workers("some example string")
    # TODO: Handle 'response' of type SearchWorkersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchWorkersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID in the workers search. |
| <code>body</code> | <code>[FarmsSearchWorkers20231012Request](amazon_deadline_cloud/models/farms_search_workers20231012_request.py) \| [FarmsSearchWorkers20231012RequestDict](amazon_deadline_cloud/models/farms_search_workers20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SearchWorkersResponse](amazon_deadline_cloud/models/search_workers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[SearchWorkersErrorBody](amazon_deadline_cloud/errors/search_workers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sessions

> Source: [Sessions](amazon_deadline_cloud/apis/sessions.py)

<details>
<summary><code>def get_session(farm_id: str, queue_id: str, job_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSessionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sessions.get_session(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.sessions.get_session(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the session. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the session. |
| <code>job_id</code> | <code>str</code> | The job ID for the session. |
| <code>session_id</code> | <code>str</code> | The session ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSessionResponse](amazon_deadline_cloud/models/get_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetSessionErrorBody](amazon_deadline_cloud/errors/get_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sessions(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSessionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists sessions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sessions.list_sessions("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type ListSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

**Async**

```python
try:
    response = await async_client.sessions.list_sessions(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the list of sessions. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the list of sessions |
| <code>job_id</code> | <code>str</code> | The job ID for the list of sessions. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSessionsResponse](amazon_deadline_cloud/models/list_sessions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListSessionsErrorBody](amazon_deadline_cloud/errors/list_sessions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sessions_for_worker(farm_id: str, fleet_id: str, worker_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSessionsForWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists sessions for a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sessions.list_sessions_for_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListSessionsForWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsForWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.sessions.list_sessions_for_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListSessionsForWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsForWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the session. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID for the session. |
| <code>worker_id</code> | <code>str</code> | The worker ID for the session. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSessionsForWorkerResponse](amazon_deadline_cloud/models/list_sessions_for_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListSessionsForWorkerErrorBody](amazon_deadline_cloud/errors/list_sessions_for_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_session(farm_id: str, queue_id: str, job_id: str, session_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobIdSessionsSessionId20231012Request | FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sessions.update_session(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.sessions.update_session(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update in the session. |
| <code>queue_id</code> | <code>str</code> | The queue ID to update in the session. |
| <code>job_id</code> | <code>str</code> | The job ID to update in the session. |
| <code>session_id</code> | <code>str</code> | The session ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesJobsJobIdSessionsSessionId20231012Request](amazon_deadline_cloud/models/farms_queues_jobs_job_id_sessions_session_id20231012_request.py) \| [FarmsQueuesJobsJobIdSessionsSessionId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs_job_id_sessions_session_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateSessionErrorBody](amazon_deadline_cloud/errors/update_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Steps

> Source: [Steps](amazon_deadline_cloud/apis/steps.py)

<details>
<summary><code>def get_step(farm_id: str, queue_id: str, job_id: str, step_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetStepResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a step.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.steps.get_step(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetStepResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStepErrorBody
```

**Async**

```python
try:
    response = await async_client.steps.get_step(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetStepResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStepErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the step. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the step. |
| <code>job_id</code> | <code>str</code> | The job ID for the step. |
| <code>step_id</code> | <code>str</code> | The step ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetStepResponse](amazon_deadline_cloud/models/get_step_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetStepErrorBody](amazon_deadline_cloud/errors/get_step_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_steps(farm_id: str, queue_id: str, job_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStepsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists steps for a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.steps.list_steps("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type ListStepsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepsErrorBody
```

**Async**

```python
try:
    response = await async_client.steps.list_steps("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type ListStepsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to include on the list of steps. |
| <code>queue_id</code> | <code>str</code> | The queue ID to include on the list of steps. |
| <code>job_id</code> | <code>str</code> | The job ID to include on the list of steps. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListStepsResponse](amazon_deadline_cloud/models/list_steps_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListStepsErrorBody](amazon_deadline_cloud/errors/list_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_step(farm_id: str, queue_id: str, job_id: str, step_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobIdStepsStepId20231012Request | FarmsQueuesJobsJobIdStepsStepId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a step.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.steps.update_step(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStepErrorBody
```

**Async**

```python
try:
    response = await async_client.steps.update_step(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStepErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>queue_id</code> | <code>str</code> | The queue ID to update. |
| <code>job_id</code> | <code>str</code> | The job ID to update. |
| <code>step_id</code> | <code>str</code> | The step ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesJobsJobIdStepsStepId20231012Request](amazon_deadline_cloud/models/farms_queues_jobs_job_id_steps_step_id20231012_request.py) \| [FarmsQueuesJobsJobIdStepsStepId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs_job_id_steps_step_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateStepErrorBody](amazon_deadline_cloud/errors/update_step_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StorageProfiles

> Source: [StorageProfiles](amazon_deadline_cloud/apis/storage_profiles.py)

<details>
<summary><code>def create_storage_profile(farm_id: str, *, x_amz_client_token: str | None = None, body: FarmsStorageProfiles20231012Request | FarmsStorageProfiles20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateStorageProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a storage profile that specifies the operating system, file type, and file location of resources used on a farm.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.create_storage_profile("some example string")
    # TODO: Handle 'response' of type CreateStorageProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStorageProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.create_storage_profile("some example string")
    # TODO: Handle 'response' of type CreateStorageProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStorageProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to connect to the storage profile. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsStorageProfiles20231012Request](amazon_deadline_cloud/models/farms_storage_profiles20231012_request.py) \| [FarmsStorageProfiles20231012RequestDict](amazon_deadline_cloud/models/farms_storage_profiles20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateStorageProfileResponse](amazon_deadline_cloud/models/create_storage_profile_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateStorageProfileErrorBody](amazon_deadline_cloud/errors/create_storage_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_deadline_cloud/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_storage_profile(farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a storage profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.delete_storage_profile("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStorageProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.delete_storage_profile("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStorageProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm from which to remove the storage profile. |
| <code>storage_profile_id</code> | <code>str</code> | The storage profile ID of the storage profile to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteStorageProfileErrorBody](amazon_deadline_cloud/errors/delete_storage_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_storage_profile(farm_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetStorageProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a storage profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.get_storage_profile("some example string", "some example string")
    # TODO: Handle 'response' of type GetStorageProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStorageProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.get_storage_profile("some example string", "some example string")
    # TODO: Handle 'response' of type GetStorageProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStorageProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the storage profile. |
| <code>storage_profile_id</code> | <code>str</code> | The storage profile ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetStorageProfileResponse](amazon_deadline_cloud/models/get_storage_profile_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetStorageProfileErrorBody](amazon_deadline_cloud/errors/get_storage_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_storage_profile_for_queue(farm_id: str, queue_id: str, storage_profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetStorageProfileForQueueResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a storage profile for a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.get_storage_profile_for_queue(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetStorageProfileForQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStorageProfileForQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.get_storage_profile_for_queue(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetStorageProfileForQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStorageProfileForQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the queue in storage profile. |
| <code>queue_id</code> | <code>str</code> | The queue ID the queue in the storage profile. |
| <code>storage_profile_id</code> | <code>str</code> | The storage profile ID for the storage profile in the queue. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetStorageProfileForQueueResponse](amazon_deadline_cloud/models/get_storage_profile_for_queue_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetStorageProfileForQueueErrorBody](amazon_deadline_cloud/errors/get_storage_profile_for_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_storage_profiles(farm_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStorageProfilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists storage profiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.list_storage_profiles("some example string")
    # TODO: Handle 'response' of type ListStorageProfilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorageProfilesErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.list_storage_profiles("some example string")
    # TODO: Handle 'response' of type ListStorageProfilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorageProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the storage profile. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListStorageProfilesResponse](amazon_deadline_cloud/models/list_storage_profiles_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListStorageProfilesErrorBody](amazon_deadline_cloud/errors/list_storage_profiles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_storage_profiles_for_queue(farm_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStorageProfilesForQueueResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists storage profiles for a queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.list_storage_profiles_for_queue("some example string", "some example string")
    # TODO: Handle 'response' of type ListStorageProfilesForQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorageProfilesForQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.list_storage_profiles_for_queue(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListStorageProfilesForQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorageProfilesForQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the queue's storage profile. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the storage profile. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListStorageProfilesForQueueResponse](amazon_deadline_cloud/models/list_storage_profiles_for_queue_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListStorageProfilesForQueueErrorBody](amazon_deadline_cloud/errors/list_storage_profiles_for_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_storage_profile(farm_id: str, storage_profile_id: str, *, x_amz_client_token: str | None = None, body: FarmsStorageProfiles20231012RequestUpdateStorageProfile | FarmsStorageProfiles20231012RequestUpdateStorageProfileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a storage profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.storage_profiles.update_storage_profile("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStorageProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.storage_profiles.update_storage_profile("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStorageProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>storage_profile_id</code> | <code>str</code> | The storage profile ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsStorageProfiles20231012RequestUpdateStorageProfile](amazon_deadline_cloud/models/farms_storage_profiles20231012_request_update_storage_profile.py) \| [FarmsStorageProfiles20231012RequestUpdateStorageProfileDict](amazon_deadline_cloud/models/farms_storage_profiles20231012_request_update_storage_profile.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateStorageProfileErrorBody](amazon_deadline_cloud/errors/update_storage_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_deadline_cloud/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tags for a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource ARN to list tags for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_deadline_cloud/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_deadline_cloud/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: ListTagsForResourceResponse | ListTagsForResourceResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags a resource using the resource's ARN and desired tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to apply tags to. |
| <code>body</code> | <code>[ListTagsForResourceResponse](amazon_deadline_cloud/models/list_tags_for_resource_response.py) \| [ListTagsForResourceResponseDict](amazon_deadline_cloud/models/list_tags_for_resource_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_deadline_cloud/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from a resource using the resource's ARN and tag to remove.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to remove the tag from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | They keys of the tag. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_deadline_cloud/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tasks

> Source: [Tasks](amazon_deadline_cloud/apis/tasks.py)

<details>
<summary><code>def get_task(farm_id: str, queue_id: str, job_id: str, step_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetTaskResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.get_task(
        "some example string",
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.get_task(
        "some example string",
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type GetTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm connected to the task. |
| <code>queue_id</code> | <code>str</code> | The queue ID for the queue connected to the task. |
| <code>job_id</code> | <code>str</code> | The job ID of the job connected to the task. |
| <code>step_id</code> | <code>str</code> | The step ID for the step connected to the task. |
| <code>task_id</code> | <code>str</code> | The task ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetTaskResponse](amazon_deadline_cloud/models/get_task_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetTaskErrorBody](amazon_deadline_cloud/errors/get_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tasks(farm_id: str, queue_id: str, job_id: str, step_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tasks for a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.list_tasks(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTasksErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.list_tasks(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID connected to the tasks. |
| <code>queue_id</code> | <code>str</code> | The queue ID connected to the tasks. |
| <code>job_id</code> | <code>str</code> | The job ID for the tasks. |
| <code>step_id</code> | <code>str</code> | The step ID for the tasks. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTasksResponse](amazon_deadline_cloud/models/list_tasks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListTasksErrorBody](amazon_deadline_cloud/errors/list_tasks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task(farm_id: str, queue_id: str, job_id: str, step_id: str, task_id: str, *, x_amz_client_token: str | None = None, body: FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request | FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.update_task(
        "some example string",
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.update_task(
        "some example string",
        "some example string",
        "some example string",
        "some example string",
        "some example string",
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>queue_id</code> | <code>str</code> | The queue ID to update. |
| <code>job_id</code> | <code>str</code> | The job ID to update. |
| <code>step_id</code> | <code>str</code> | The step ID to update. |
| <code>task_id</code> | <code>str</code> | The task ID to update. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012Request](amazon_deadline_cloud/models/farms_queues_jobs_job_id_steps_step_id_tasks_task_id20231012_request.py) \| [FarmsQueuesJobsJobIdStepsStepIdTasksTaskId20231012RequestDict](amazon_deadline_cloud/models/farms_queues_jobs_job_id_steps_step_id_tasks_task_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateTaskErrorBody](amazon_deadline_cloud/errors/update_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Volumes

> Source: [Volumes](amazon_deadline_cloud/apis/volumes.py)

<details>
<summary><code>def delete_volume(farm_id: str, fleet_id: str, volume_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a persistent volume.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.volumes.delete_volume("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVolumeErrorBody
```

**Async**

```python
try:
    response = await async_client.volumes.delete_volume(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVolumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm that contains the fleet. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the fleet that contains the volume. |
| <code>volume_id</code> | <code>str</code> | The volume ID of the volume to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteVolumeErrorBody](amazon_deadline_cloud/errors/delete_volume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_volume(farm_id: str, fleet_id: str, volume_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetVolumeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a persistent volume.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.volumes.get_volume("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type GetVolumeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVolumeErrorBody
```

**Async**

```python
try:
    response = await async_client.volumes.get_volume(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetVolumeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVolumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm that contains the fleet. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the fleet that contains the volume. |
| <code>volume_id</code> | <code>str</code> | The volume ID of the volume to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetVolumeResponse](amazon_deadline_cloud/models/get_volume_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetVolumeErrorBody](amazon_deadline_cloud/errors/get_volume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_volumes(farm_id: str, fleet_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListVolumesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the persistent volumes in a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.volumes.list_volumes("some example string", "some example string")
    # TODO: Handle 'response' of type ListVolumesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVolumesErrorBody
```

**Async**

```python
try:
    response = await async_client.volumes.list_volumes("some example string", "some example string")
    # TODO: Handle 'response' of type ListVolumesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVolumesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm that contains the fleet. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the fleet that contains the volumes. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListVolumesResponse](amazon_deadline_cloud/models/list_volumes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListVolumesErrorBody](amazon_deadline_cloud/errors/list_volumes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workers

> Source: [Workers](amazon_deadline_cloud/apis/workers.py)

<details>
<summary><code>def create_worker(farm_id: str, fleet_id: str, *, x_amz_client_token: str | None = None, body: FarmsFleetsWorkers20231012Request | FarmsFleetsWorkers20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a worker. A worker tells your instance how much processing power (vCPU), and memory (GiB) you’ll need to assemble the digital assets held within a particular instance. You can specify certain instance types to use, or let the worker know which instances types to exclude. Deadline Cloud limits the number of workers to less than or equal to the fleet's maximum worker count. The service maintains eventual consistency for the worker count. If you make multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's maximum worker count. For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two quick CreateWorker calls might successfully create 2 workers instead of 1, resulting in 11 total workers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workers.create_worker("some example string", "some example string")
    # TODO: Handle 'response' of type CreateWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.workers.create_worker("some example string", "some example string")
    # TODO: Handle 'response' of type CreateWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the farm to connect to the worker. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID to connect to the worker. |
| <code>x_amz_client_token</code> | <code>str \| None</code> | The unique token which the server uses to recognize retries of the same request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FarmsFleetsWorkers20231012Request](amazon_deadline_cloud/models/farms_fleets_workers20231012_request.py) \| [FarmsFleetsWorkers20231012RequestDict](amazon_deadline_cloud/models/farms_fleets_workers20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateWorkerResponse](amazon_deadline_cloud/models/create_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[CreateWorkerErrorBody](amazon_deadline_cloud/errors/create_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_worker(farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workers.delete_worker("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.workers.delete_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID of the worker to delete. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the worker to delete. |
| <code>worker_id</code> | <code>str</code> | The worker ID of the worker to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[DeleteWorkerErrorBody](amazon_deadline_cloud/errors/delete_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_worker(farm_id: str, fleet_id: str, worker_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workers.get_worker("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type GetWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.workers.get_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID for the worker. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the worker. |
| <code>worker_id</code> | <code>str</code> | The worker ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetWorkerResponse](amazon_deadline_cloud/models/get_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[GetWorkerErrorBody](amazon_deadline_cloud/errors/get_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workers(farm_id: str, fleet_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWorkersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists workers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workers.list_workers("some example string", "some example string")
    # TODO: Handle 'response' of type ListWorkersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkersErrorBody
```

**Async**

```python
try:
    response = await async_client.workers.list_workers("some example string", "some example string")
    # TODO: Handle 'response' of type ListWorkersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID connected to the workers. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID of the workers. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or null to start from the beginning.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential pages.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWorkersResponse](amazon_deadline_cloud/models/list_workers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[ListWorkersErrorBody](amazon_deadline_cloud/errors/list_workers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_worker(farm_id: str, fleet_id: str, worker_id: str, *, body: FarmsFleetsWorkersWorkerId20231012Request | FarmsFleetsWorkersWorkerId20231012RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateWorkerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a worker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workers.update_worker("some example string", "some example string", "some example string")
    # TODO: Handle 'response' of type UpdateWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWorkerErrorBody
```

**Async**

```python
try:
    response = await async_client.workers.update_worker(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateWorkerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWorkerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>farm_id</code> | <code>str</code> | The farm ID to update. |
| <code>fleet_id</code> | <code>str</code> | The fleet ID to update. |
| <code>worker_id</code> | <code>str</code> | The worker ID to update. |
| <code>body</code> | <code>[FarmsFleetsWorkersWorkerId20231012Request](amazon_deadline_cloud/models/farms_fleets_workers_worker_id20231012_request.py) \| [FarmsFleetsWorkersWorkerId20231012RequestDict](amazon_deadline_cloud/models/farms_fleets_workers_worker_id20231012_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_deadline_cloud/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateWorkerResponse](amazon_deadline_cloud/models/update_worker_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_deadline_cloud/core/exceptions.py)&#91;[UpdateWorkerErrorBody](amazon_deadline_cloud/errors/update_worker_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_deadline_cloud/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_deadline_cloud/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_deadline_cloud/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_deadline_cloud/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_deadline_cloud/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_deadline_cloud/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_deadline_cloud/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

