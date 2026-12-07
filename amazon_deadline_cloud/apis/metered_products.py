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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_metered_product_error import DeleteMeteredProductErrorBody, delete_metered_product_error_mapper
from ..errors.list_available_metered_products_error import (
    ListAvailableMeteredProductsErrorBody,
    list_available_metered_products_error_mapper,
)
from ..errors.list_metered_products_error import ListMeteredProductsErrorBody, list_metered_products_error_mapper
from ..errors.put_metered_product_error import PutMeteredProductErrorBody, put_metered_product_error_mapper
from ..models.list_available_metered_products_response import ListAvailableMeteredProductsResponse
from ..models.list_metered_products_response import ListMeteredProductsResponse
from ..server.server import Server


class MeteredProducts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MeteredProductsWithRawResponse(client, server, auth)

    def delete_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a metered product.

        Args:
            license_endpoint_id: The ID of the license endpoint from which to remove the metered product.
            product_id: The product ID to remove from the license endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_metered_product(
                license_endpoint_id, product_id, request_options=request_options
            ),
        )

    def list_available_metered_products(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAvailableMeteredProductsResponse:
        """A list of the available metered products.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerErrorException ThrottlingException ``error`` is ``ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_available_metered_products(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_metered_products(
        self,
        license_endpoint_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMeteredProductsResponse:
        """Lists metered products.

        Args:
            license_endpoint_id: The license endpoint ID to include on the list of metered products.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_metered_products(
                license_endpoint_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def put_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Adds a metered product.

        Args:
            license_endpoint_id: The license endpoint ID to add to the metered product.
            product_id: The product ID to add to the metered product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.put_metered_product(
                license_endpoint_id, product_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MeteredProductsWithRawResponse:
        return self._with_raw_response


class AsyncMeteredProducts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMeteredProductsWithRawResponse(client, server, auth)

    async def delete_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a metered product.

        Args:
            license_endpoint_id: The ID of the license endpoint from which to remove the metered product.
            product_id: The product ID to remove from the license endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_metered_product(
                license_endpoint_id, product_id, request_options=request_options
            ),
        )

    async def list_available_metered_products(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAvailableMeteredProductsResponse:
        """A list of the available metered products.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerErrorException ThrottlingException ``error`` is ``ThrottlingException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_available_metered_products(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_metered_products(
        self,
        license_endpoint_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMeteredProductsResponse:
        """Lists metered products.

        Args:
            license_endpoint_id: The license endpoint ID to include on the list of metered products.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_metered_products(
                license_endpoint_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def put_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Adds a metered product.

        Args:
            license_endpoint_id: The license endpoint ID to add to the metered product.
            product_id: The product ID to add to the metered product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerErrorException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_metered_product(
                license_endpoint_id, product_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMeteredProductsWithRawResponse:
        return self._with_raw_response


class MeteredProductsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMeteredProductErrorBody]:
        """Deletes a metered product.

        Args:
            license_endpoint_id: The ID of the license endpoint from which to remove the metered product.
            product_id: The product ID to remove from the license endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/license-endpoints/{licenseEndpointId}/metered-products/{productId}"
            ),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id), param[str]("productId", product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_metered_product_error_mapper,
            request_options=request_options,
        )

    def list_available_metered_products(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAvailableMeteredProductsResponse, ListAvailableMeteredProductsErrorBody]:
        """A list of the available metered products.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/metered-products"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAvailableMeteredProductsResponse],
            error_mapper=list_available_metered_products_error_mapper,
            request_options=request_options,
        )

    def list_metered_products(
        self,
        license_endpoint_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMeteredProductsResponse, ListMeteredProductsErrorBody]:
        """Lists metered products.

        Args:
            license_endpoint_id: The license endpoint ID to include on the list of metered products.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/license-endpoints/{licenseEndpointId}/metered-products"),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMeteredProductsResponse],
            error_mapper=list_metered_products_error_mapper,
            request_options=request_options,
        )

    def put_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PutMeteredProductErrorBody]:
        """Adds a metered product.

        Args:
            license_endpoint_id: The license endpoint ID to add to the metered product.
            product_id: The product ID to add to the metered product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/2023-10-12/license-endpoints/{licenseEndpointId}/metered-products/{productId}"
            ),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id), param[str]("productId", product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_metered_product_error_mapper,
            request_options=request_options,
        )


class AsyncMeteredProductsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMeteredProductErrorBody]:
        """Deletes a metered product.

        Args:
            license_endpoint_id: The ID of the license endpoint from which to remove the metered product.
            product_id: The product ID to remove from the license endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2023-10-12/license-endpoints/{licenseEndpointId}/metered-products/{productId}"
            ),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id), param[str]("productId", product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_metered_product_error_mapper,
            request_options=request_options,
        )

    async def list_available_metered_products(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAvailableMeteredProductsResponse, ListAvailableMeteredProductsErrorBody]:
        """A list of the available metered products.

        Args:
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/metered-products"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAvailableMeteredProductsResponse],
            error_mapper=list_available_metered_products_error_mapper,
            request_options=request_options,
        )

    async def list_metered_products(
        self,
        license_endpoint_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMeteredProductsResponse, ListMeteredProductsErrorBody]:
        """Lists metered products.

        Args:
            license_endpoint_id: The license endpoint ID to include on the list of metered products.
            next_token: The token for the next set of results, or null to start from the beginning.
            max_results: The maximum number of results to return. Use this parameter with NextToken to get results as a
                set of sequential pages.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2023-10-12/license-endpoints/{licenseEndpointId}/metered-products"),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMeteredProductsResponse],
            error_mapper=list_metered_products_error_mapper,
            request_options=request_options,
        )

    async def put_metered_product(
        self, license_endpoint_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PutMeteredProductErrorBody]:
        """Adds a metered product.

        Args:
            license_endpoint_id: The license endpoint ID to add to the metered product.
            product_id: The product ID to add to the metered product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/2023-10-12/license-endpoints/{licenseEndpointId}/metered-products/{productId}"
            ),
            path_params=[param[str]("licenseEndpointId", license_endpoint_id), param[str]("productId", product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_metered_product_error_mapper,
            request_options=request_options,
        )
