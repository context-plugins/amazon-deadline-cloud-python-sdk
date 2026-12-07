from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_budget_error import CreateBudgetErrorBody, create_budget_error_mapper
from ..errors.delete_budget_error import DeleteBudgetErrorBody, delete_budget_error_mapper
from ..errors.get_budget_error import GetBudgetErrorBody, get_budget_error_mapper
from ..errors.list_budgets_error import ListBudgetsErrorBody, list_budgets_error_mapper
from ..errors.update_budget_error import UpdateBudgetErrorBody, update_budget_error_mapper
from ..models.create_budget_response import CreateBudgetResponse
from ..models.enums.status_list_budgets import StatusListBudgetsOrStr
from ..models.farms_budgets20231012_request import FarmsBudgets20231012Request, FarmsBudgets20231012RequestDict
from ..models.farms_budgets20231012_request_update_budget import (
    FarmsBudgets20231012RequestUpdateBudget,
    FarmsBudgets20231012RequestUpdateBudgetDict,
)
from ..models.get_budget_response import GetBudgetResponse
from ..models.list_budgets_response import ListBudgetsResponse
from ..server.server import Server


class Budgets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BudgetsWithRawResponse(client, server, auth)

    def create_budget(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBudgetResponse:
        """Creates a budget to set spending thresholds for your rendering activity.

        Args:
            farm_id: The farm ID to include in this budget.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_budget(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    def delete_budget(
        self, farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a budget.

        Args:
            farm_id: The farm ID of the farm to remove from the budget.
            budget_id: The budget ID of the budget to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_budget(farm_id, budget_id, request_options=request_options))

    def get_budget(
        self, farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBudgetResponse:
        """Get a budget.

        Args:
            farm_id: The farm ID of the farm connected to the budget.
            budget_id: The budget ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_budget(farm_id, budget_id, request_options=request_options))

    def list_budgets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListBudgetsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBudgetsResponse:
        """A list of budgets in a farm.

        Args:
            farm_id: The farm ID associated with the budgets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            status: The status to list for the budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_budgets(
                farm_id, next_token=next_token, max_results=max_results, status=status, request_options=request_options
            ),
        )

    def update_budget(
        self,
        farm_id: str,
        budget_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a budget that sets spending thresholds for rendering activity.

        Args:
            farm_id: The farm ID of the budget to update.
            budget_id: The budget ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_budget(
                farm_id, budget_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BudgetsWithRawResponse:
        return self._with_raw_response


class AsyncBudgets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBudgetsWithRawResponse(client, server, auth)

    async def create_budget(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBudgetResponse:
        """Creates a budget to set spending thresholds for your rendering activity.

        Args:
            farm_id: The farm ID to include in this budget.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_budget(
                farm_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_budget(
        self, farm_id: str, budget_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a budget.

        Args:
            farm_id: The farm ID of the farm to remove from the budget.
            budget_id: The budget ID of the budget to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.delete_budget(farm_id, budget_id, request_options=request_options))

    async def get_budget(
        self, farm_id: str, budget_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBudgetResponse:
        """Get a budget.

        Args:
            farm_id: The farm ID of the farm connected to the budget.
            budget_id: The budget ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_budget(farm_id, budget_id, request_options=request_options))

    async def list_budgets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListBudgetsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBudgetsResponse:
        """A list of budgets in a farm.

        Args:
            farm_id: The farm ID associated with the budgets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            status: The status to list for the budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_budgets(
                farm_id, next_token=next_token, max_results=max_results, status=status, request_options=request_options
            ),
        )

    async def update_budget(
        self,
        farm_id: str,
        budget_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a budget that sets spending thresholds for rendering activity.

        Args:
            farm_id: The farm ID of the budget to update.
            budget_id: The budget ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_budget(
                farm_id, budget_id, x_amz_client_token=x_amz_client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBudgetsWithRawResponse:
        return self._with_raw_response


class BudgetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_budget(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBudgetResponse, CreateBudgetErrorBody]:
        """Creates a budget to set spending thresholds for your rendering activity.

        Args:
            farm_id: The farm ID to include in this budget.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBudgetResponse],
            error_mapper=create_budget_error_mapper,
            request_options=request_options,
        )

    def delete_budget(
        self, farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteBudgetErrorBody]:
        """Deletes a budget.

        Args:
            farm_id: The farm ID of the farm to remove from the budget.
            budget_id: The budget ID of the budget to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets/{budgetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("budgetId", budget_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_budget_error_mapper,
            request_options=request_options,
        )

    def get_budget(
        self, farm_id: str, budget_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBudgetResponse, GetBudgetErrorBody]:
        """Get a budget.

        Args:
            farm_id: The farm ID of the farm connected to the budget.
            budget_id: The budget ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets/{budgetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("budgetId", budget_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBudgetResponse],
            error_mapper=get_budget_error_mapper,
            request_options=request_options,
        )

    def list_budgets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListBudgetsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBudgetsResponse, ListBudgetsErrorBody]:
        """A list of budgets in a farm.

        Args:
            farm_id: The farm ID associated with the budgets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            status: The status to list for the budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[StatusListBudgetsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBudgetsResponse],
            error_mapper=list_budgets_error_mapper,
            request_options=request_options,
        )

    def update_budget(
        self,
        farm_id: str,
        budget_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateBudgetErrorBody]:
        """Updates a budget that sets spending thresholds for rendering activity.

        Args:
            farm_id: The farm ID of the budget to update.
            budget_id: The budget ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets/{budgetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("budgetId", budget_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_budget_error_mapper,
            request_options=request_options,
        )


class AsyncBudgetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_budget(
        self,
        farm_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBudgetResponse, CreateBudgetErrorBody]:
        """Creates a budget to set spending thresholds for your rendering activity.

        Args:
            farm_id: The farm ID to include in this budget.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets"),
            path_params=[param[str]("farmId", farm_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FarmsBudgets20231012Request | FarmsBudgets20231012RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBudgetResponse],
            error_mapper=create_budget_error_mapper,
            request_options=request_options,
        )

    async def delete_budget(
        self, farm_id: str, budget_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteBudgetErrorBody]:
        """Deletes a budget.

        Args:
            farm_id: The farm ID of the farm to remove from the budget.
            budget_id: The budget ID of the budget to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets/{budgetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("budgetId", budget_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_budget_error_mapper,
            request_options=request_options,
        )

    async def get_budget(
        self, farm_id: str, budget_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBudgetResponse, GetBudgetErrorBody]:
        """Get a budget.

        Args:
            farm_id: The farm ID of the farm connected to the budget.
            budget_id: The budget ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets/{budgetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("budgetId", budget_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBudgetResponse],
            error_mapper=get_budget_error_mapper,
            request_options=request_options,
        )

    async def list_budgets(
        self,
        farm_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListBudgetsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBudgetsResponse, ListBudgetsErrorBody]:
        """A list of budgets in a farm.

        Args:
            farm_id: The farm ID associated with the budgets.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            status: The status to list for the budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets"),
            path_params=[param[str]("farmId", farm_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[StatusListBudgetsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBudgetsResponse],
            error_mapper=list_budgets_error_mapper,
            request_options=request_options,
        )

    async def update_budget(
        self,
        farm_id: str,
        budget_id: str,
        *,
        x_amz_client_token: str | None = None,
        body: FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateBudgetErrorBody]:
        """Updates a budget that sets spending thresholds for rendering activity.

        Args:
            farm_id: The farm ID of the budget to update.
            budget_id: The budget ID to update.
            x_amz_client_token: The unique token which the server uses to recognize retries of the same request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/2023-10-12/farms/{farmId}/budgets/{budgetId}"),
            path_params=[param[str]("farmId", farm_id), param[str]("budgetId", budget_id)],
            headers=[
                param[str | None]("X-Amz-Client-Token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                FarmsBudgets20231012RequestUpdateBudget | FarmsBudgets20231012RequestUpdateBudgetDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_budget_error_mapper,
            request_options=request_options,
        )
