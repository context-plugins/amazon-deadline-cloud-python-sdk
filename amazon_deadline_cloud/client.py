from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.budgets import Budgets
from .apis.environments import Environments
from .apis.farms import Farms
from .apis.fleets import Fleets
from .apis.jobs import Jobs
from .apis.license_endpoints import LicenseEndpoints
from .apis.limits import Limits
from .apis.members import Members
from .apis.metered_products import MeteredProducts
from .apis.monitors import Monitors
from .apis.operations import Operations
from .apis.queue_fleet_associations import QueueFleetAssociations
from .apis.queue_limit_associations import QueueLimitAssociations
from .apis.queues import Queues
from .apis.search import Search
from .apis.sessions import Sessions
from .apis.steps import Steps
from .apis.storage_profiles import StorageProfiles
from .apis.tags import Tags
from .apis.tasks import Tasks
from .apis.volumes import Volumes
from .apis.workers import Workers
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDeadlineCloudClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonDeadlineCloudClient(BaseAmazonDeadlineCloudClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def budgets(self) -> Budgets:
        return Budgets(self._raw_client, self._server, self._auth)

    @cached_property
    def environments(self) -> Environments:
        return Environments(self._raw_client, self._server, self._auth)

    @cached_property
    def farms(self) -> Farms:
        return Farms(self._raw_client, self._server, self._auth)

    @cached_property
    def fleets(self) -> Fleets:
        return Fleets(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> Jobs:
        return Jobs(self._raw_client, self._server, self._auth)

    @cached_property
    def license_endpoints(self) -> LicenseEndpoints:
        return LicenseEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def limits(self) -> Limits:
        return Limits(self._raw_client, self._server, self._auth)

    @cached_property
    def members(self) -> Members:
        return Members(self._raw_client, self._server, self._auth)

    @cached_property
    def metered_products(self) -> MeteredProducts:
        return MeteredProducts(self._raw_client, self._server, self._auth)

    @cached_property
    def monitors(self) -> Monitors:
        return Monitors(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def queue_fleet_associations(self) -> QueueFleetAssociations:
        return QueueFleetAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def queue_limit_associations(self) -> QueueLimitAssociations:
        return QueueLimitAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def queues(self) -> Queues:
        return Queues(self._raw_client, self._server, self._auth)

    @cached_property
    def search(self) -> Search:
        return Search(self._raw_client, self._server, self._auth)

    @cached_property
    def sessions(self) -> Sessions:
        return Sessions(self._raw_client, self._server, self._auth)

    @cached_property
    def steps(self) -> Steps:
        return Steps(self._raw_client, self._server, self._auth)

    @cached_property
    def storage_profiles(self) -> StorageProfiles:
        return StorageProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> Tasks:
        return Tasks(self._raw_client, self._server, self._auth)

    @cached_property
    def volumes(self) -> Volumes:
        return Volumes(self._raw_client, self._server, self._auth)

    @cached_property
    def workers(self) -> Workers:
        return Workers(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonDeadlineCloudClient
