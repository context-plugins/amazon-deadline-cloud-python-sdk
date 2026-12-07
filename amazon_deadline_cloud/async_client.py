from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.budgets import AsyncBudgets
from .apis.environments import AsyncEnvironments
from .apis.farms import AsyncFarms
from .apis.fleets import AsyncFleets
from .apis.jobs import AsyncJobs
from .apis.license_endpoints import AsyncLicenseEndpoints
from .apis.limits import AsyncLimits
from .apis.members import AsyncMembers
from .apis.metered_products import AsyncMeteredProducts
from .apis.monitors import AsyncMonitors
from .apis.operations import AsyncOperations
from .apis.queue_fleet_associations import AsyncQueueFleetAssociations
from .apis.queue_limit_associations import AsyncQueueLimitAssociations
from .apis.queues import AsyncQueues
from .apis.search import AsyncSearch
from .apis.sessions import AsyncSessions
from .apis.steps import AsyncSteps
from .apis.storage_profiles import AsyncStorageProfiles
from .apis.tags import AsyncTags
from .apis.tasks import AsyncTasks
from .apis.volumes import AsyncVolumes
from .apis.workers import AsyncWorkers
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDeadlineCloudClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonDeadlineCloudClient(BaseAmazonDeadlineCloudClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonDeadlineCloudClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_DEADLINE_CLOUD_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def budgets(self) -> AsyncBudgets:
        return AsyncBudgets(self._raw_client, self._server, self._auth)

    @cached_property
    def environments(self) -> AsyncEnvironments:
        return AsyncEnvironments(self._raw_client, self._server, self._auth)

    @cached_property
    def farms(self) -> AsyncFarms:
        return AsyncFarms(self._raw_client, self._server, self._auth)

    @cached_property
    def fleets(self) -> AsyncFleets:
        return AsyncFleets(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> AsyncJobs:
        return AsyncJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def license_endpoints(self) -> AsyncLicenseEndpoints:
        return AsyncLicenseEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def limits(self) -> AsyncLimits:
        return AsyncLimits(self._raw_client, self._server, self._auth)

    @cached_property
    def members(self) -> AsyncMembers:
        return AsyncMembers(self._raw_client, self._server, self._auth)

    @cached_property
    def metered_products(self) -> AsyncMeteredProducts:
        return AsyncMeteredProducts(self._raw_client, self._server, self._auth)

    @cached_property
    def monitors(self) -> AsyncMonitors:
        return AsyncMonitors(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def queue_fleet_associations(self) -> AsyncQueueFleetAssociations:
        return AsyncQueueFleetAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def queue_limit_associations(self) -> AsyncQueueLimitAssociations:
        return AsyncQueueLimitAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def queues(self) -> AsyncQueues:
        return AsyncQueues(self._raw_client, self._server, self._auth)

    @cached_property
    def search(self) -> AsyncSearch:
        return AsyncSearch(self._raw_client, self._server, self._auth)

    @cached_property
    def sessions(self) -> AsyncSessions:
        return AsyncSessions(self._raw_client, self._server, self._auth)

    @cached_property
    def steps(self) -> AsyncSteps:
        return AsyncSteps(self._raw_client, self._server, self._auth)

    @cached_property
    def storage_profiles(self) -> AsyncStorageProfiles:
        return AsyncStorageProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> AsyncTasks:
        return AsyncTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def volumes(self) -> AsyncVolumes:
        return AsyncVolumes(self._raw_client, self._server, self._auth)

    @cached_property
    def workers(self) -> AsyncWorkers:
        return AsyncWorkers(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonDeadlineCloudClient
