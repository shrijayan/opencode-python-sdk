# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from .job import (
    JobResource,
    AsyncJobResource,
    JobResourceWithRawResponse,
    AsyncJobResourceWithRawResponse,
    JobResourceWithStreamingResponse,
    AsyncJobResourceWithStreamingResponse,
)
from .blob import (
    BlobResource,
    AsyncBlobResource,
    BlobResourceWithRawResponse,
    AsyncBlobResourceWithRawResponse,
    BlobResourceWithStreamingResponse,
    AsyncBlobResourceWithStreamingResponse,
)
from .media import (
    MediaResource,
    AsyncMediaResource,
    MediaResourceWithRawResponse,
    AsyncMediaResourceWithRawResponse,
    MediaResourceWithStreamingResponse,
    AsyncMediaResourceWithStreamingResponse,
)
from .space import (
    SpaceResource,
    AsyncSpaceResource,
    SpaceResourceWithRawResponse,
    AsyncSpaceResourceWithRawResponse,
    SpaceResourceWithStreamingResponse,
    AsyncSpaceResourceWithStreamingResponse,
)
from .secret import (
    SecretResource,
    AsyncSecretResource,
    SecretResourceWithRawResponse,
    AsyncSecretResourceWithRawResponse,
    SecretResourceWithStreamingResponse,
    AsyncSecretResourceWithStreamingResponse,
)
from .browser import (
    BrowserResource,
    AsyncBrowserResource,
    BrowserResourceWithRawResponse,
    AsyncBrowserResourceWithRawResponse,
    BrowserResourceWithStreamingResponse,
    AsyncBrowserResourceWithStreamingResponse,
)
from ..._compat import cached_property
from .artifacts import (
    ArtifactsResource,
    AsyncArtifactsResource,
    ArtifactsResourceWithRawResponse,
    AsyncArtifactsResourceWithRawResponse,
    ArtifactsResourceWithStreamingResponse,
    AsyncArtifactsResourceWithStreamingResponse,
)
from .push.push import (
    PushResource,
    AsyncPushResource,
    PushResourceWithRawResponse,
    AsyncPushResourceWithRawResponse,
    PushResourceWithStreamingResponse,
    AsyncPushResourceWithStreamingResponse,
)
from .automation import (
    AutomationResource,
    AsyncAutomationResource,
    AutomationResourceWithRawResponse,
    AsyncAutomationResourceWithRawResponse,
    AutomationResourceWithStreamingResponse,
    AsyncAutomationResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from .persistent_pty import (
    PersistentPtyResource,
    AsyncPersistentPtyResource,
    PersistentPtyResourceWithRawResponse,
    AsyncPersistentPtyResourceWithRawResponse,
    PersistentPtyResourceWithStreamingResponse,
    AsyncPersistentPtyResourceWithStreamingResponse,
)
from .machine.machine import (
    MachineResource,
    AsyncMachineResource,
    MachineResourceWithRawResponse,
    AsyncMachineResourceWithRawResponse,
    MachineResourceWithStreamingResponse,
    AsyncMachineResourceWithStreamingResponse,
)

__all__ = ["ExperimentalResource", "AsyncExperimentalResource"]


class ExperimentalResource(SyncAPIResource):
    @cached_property
    def persistent_pty(self) -> PersistentPtyResource:
        return PersistentPtyResource(self._client)

    @cached_property
    def artifacts(self) -> ArtifactsResource:
        return ArtifactsResource(self._client)

    @cached_property
    def automation(self) -> AutomationResource:
        return AutomationResource(self._client)

    @cached_property
    def blob(self) -> BlobResource:
        return BlobResource(self._client)

    @cached_property
    def browser(self) -> BrowserResource:
        return BrowserResource(self._client)

    @cached_property
    def job(self) -> JobResource:
        return JobResource(self._client)

    @cached_property
    def machine(self) -> MachineResource:
        return MachineResource(self._client)

    @cached_property
    def media(self) -> MediaResource:
        return MediaResource(self._client)

    @cached_property
    def push(self) -> PushResource:
        return PushResource(self._client)

    @cached_property
    def secret(self) -> SecretResource:
        return SecretResource(self._client)

    @cached_property
    def space(self) -> SpaceResource:
        return SpaceResource(self._client)

    @cached_property
    def with_raw_response(self) -> ExperimentalResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return ExperimentalResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ExperimentalResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return ExperimentalResourceWithStreamingResponse(self)


class AsyncExperimentalResource(AsyncAPIResource):
    @cached_property
    def persistent_pty(self) -> AsyncPersistentPtyResource:
        return AsyncPersistentPtyResource(self._client)

    @cached_property
    def artifacts(self) -> AsyncArtifactsResource:
        return AsyncArtifactsResource(self._client)

    @cached_property
    def automation(self) -> AsyncAutomationResource:
        return AsyncAutomationResource(self._client)

    @cached_property
    def blob(self) -> AsyncBlobResource:
        return AsyncBlobResource(self._client)

    @cached_property
    def browser(self) -> AsyncBrowserResource:
        return AsyncBrowserResource(self._client)

    @cached_property
    def job(self) -> AsyncJobResource:
        return AsyncJobResource(self._client)

    @cached_property
    def machine(self) -> AsyncMachineResource:
        return AsyncMachineResource(self._client)

    @cached_property
    def media(self) -> AsyncMediaResource:
        return AsyncMediaResource(self._client)

    @cached_property
    def push(self) -> AsyncPushResource:
        return AsyncPushResource(self._client)

    @cached_property
    def secret(self) -> AsyncSecretResource:
        return AsyncSecretResource(self._client)

    @cached_property
    def space(self) -> AsyncSpaceResource:
        return AsyncSpaceResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncExperimentalResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncExperimentalResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncExperimentalResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncExperimentalResourceWithStreamingResponse(self)


class ExperimentalResourceWithRawResponse:
    def __init__(self, experimental: ExperimentalResource) -> None:
        self._experimental = experimental

    @cached_property
    def persistent_pty(self) -> PersistentPtyResourceWithRawResponse:
        return PersistentPtyResourceWithRawResponse(self._experimental.persistent_pty)

    @cached_property
    def artifacts(self) -> ArtifactsResourceWithRawResponse:
        return ArtifactsResourceWithRawResponse(self._experimental.artifacts)

    @cached_property
    def automation(self) -> AutomationResourceWithRawResponse:
        return AutomationResourceWithRawResponse(self._experimental.automation)

    @cached_property
    def blob(self) -> BlobResourceWithRawResponse:
        return BlobResourceWithRawResponse(self._experimental.blob)

    @cached_property
    def browser(self) -> BrowserResourceWithRawResponse:
        return BrowserResourceWithRawResponse(self._experimental.browser)

    @cached_property
    def job(self) -> JobResourceWithRawResponse:
        return JobResourceWithRawResponse(self._experimental.job)

    @cached_property
    def machine(self) -> MachineResourceWithRawResponse:
        return MachineResourceWithRawResponse(self._experimental.machine)

    @cached_property
    def media(self) -> MediaResourceWithRawResponse:
        return MediaResourceWithRawResponse(self._experimental.media)

    @cached_property
    def push(self) -> PushResourceWithRawResponse:
        return PushResourceWithRawResponse(self._experimental.push)

    @cached_property
    def secret(self) -> SecretResourceWithRawResponse:
        return SecretResourceWithRawResponse(self._experimental.secret)

    @cached_property
    def space(self) -> SpaceResourceWithRawResponse:
        return SpaceResourceWithRawResponse(self._experimental.space)


class AsyncExperimentalResourceWithRawResponse:
    def __init__(self, experimental: AsyncExperimentalResource) -> None:
        self._experimental = experimental

    @cached_property
    def persistent_pty(self) -> AsyncPersistentPtyResourceWithRawResponse:
        return AsyncPersistentPtyResourceWithRawResponse(self._experimental.persistent_pty)

    @cached_property
    def artifacts(self) -> AsyncArtifactsResourceWithRawResponse:
        return AsyncArtifactsResourceWithRawResponse(self._experimental.artifacts)

    @cached_property
    def automation(self) -> AsyncAutomationResourceWithRawResponse:
        return AsyncAutomationResourceWithRawResponse(self._experimental.automation)

    @cached_property
    def blob(self) -> AsyncBlobResourceWithRawResponse:
        return AsyncBlobResourceWithRawResponse(self._experimental.blob)

    @cached_property
    def browser(self) -> AsyncBrowserResourceWithRawResponse:
        return AsyncBrowserResourceWithRawResponse(self._experimental.browser)

    @cached_property
    def job(self) -> AsyncJobResourceWithRawResponse:
        return AsyncJobResourceWithRawResponse(self._experimental.job)

    @cached_property
    def machine(self) -> AsyncMachineResourceWithRawResponse:
        return AsyncMachineResourceWithRawResponse(self._experimental.machine)

    @cached_property
    def media(self) -> AsyncMediaResourceWithRawResponse:
        return AsyncMediaResourceWithRawResponse(self._experimental.media)

    @cached_property
    def push(self) -> AsyncPushResourceWithRawResponse:
        return AsyncPushResourceWithRawResponse(self._experimental.push)

    @cached_property
    def secret(self) -> AsyncSecretResourceWithRawResponse:
        return AsyncSecretResourceWithRawResponse(self._experimental.secret)

    @cached_property
    def space(self) -> AsyncSpaceResourceWithRawResponse:
        return AsyncSpaceResourceWithRawResponse(self._experimental.space)


class ExperimentalResourceWithStreamingResponse:
    def __init__(self, experimental: ExperimentalResource) -> None:
        self._experimental = experimental

    @cached_property
    def persistent_pty(self) -> PersistentPtyResourceWithStreamingResponse:
        return PersistentPtyResourceWithStreamingResponse(self._experimental.persistent_pty)

    @cached_property
    def artifacts(self) -> ArtifactsResourceWithStreamingResponse:
        return ArtifactsResourceWithStreamingResponse(self._experimental.artifacts)

    @cached_property
    def automation(self) -> AutomationResourceWithStreamingResponse:
        return AutomationResourceWithStreamingResponse(self._experimental.automation)

    @cached_property
    def blob(self) -> BlobResourceWithStreamingResponse:
        return BlobResourceWithStreamingResponse(self._experimental.blob)

    @cached_property
    def browser(self) -> BrowserResourceWithStreamingResponse:
        return BrowserResourceWithStreamingResponse(self._experimental.browser)

    @cached_property
    def job(self) -> JobResourceWithStreamingResponse:
        return JobResourceWithStreamingResponse(self._experimental.job)

    @cached_property
    def machine(self) -> MachineResourceWithStreamingResponse:
        return MachineResourceWithStreamingResponse(self._experimental.machine)

    @cached_property
    def media(self) -> MediaResourceWithStreamingResponse:
        return MediaResourceWithStreamingResponse(self._experimental.media)

    @cached_property
    def push(self) -> PushResourceWithStreamingResponse:
        return PushResourceWithStreamingResponse(self._experimental.push)

    @cached_property
    def secret(self) -> SecretResourceWithStreamingResponse:
        return SecretResourceWithStreamingResponse(self._experimental.secret)

    @cached_property
    def space(self) -> SpaceResourceWithStreamingResponse:
        return SpaceResourceWithStreamingResponse(self._experimental.space)


class AsyncExperimentalResourceWithStreamingResponse:
    def __init__(self, experimental: AsyncExperimentalResource) -> None:
        self._experimental = experimental

    @cached_property
    def persistent_pty(self) -> AsyncPersistentPtyResourceWithStreamingResponse:
        return AsyncPersistentPtyResourceWithStreamingResponse(self._experimental.persistent_pty)

    @cached_property
    def artifacts(self) -> AsyncArtifactsResourceWithStreamingResponse:
        return AsyncArtifactsResourceWithStreamingResponse(self._experimental.artifacts)

    @cached_property
    def automation(self) -> AsyncAutomationResourceWithStreamingResponse:
        return AsyncAutomationResourceWithStreamingResponse(self._experimental.automation)

    @cached_property
    def blob(self) -> AsyncBlobResourceWithStreamingResponse:
        return AsyncBlobResourceWithStreamingResponse(self._experimental.blob)

    @cached_property
    def browser(self) -> AsyncBrowserResourceWithStreamingResponse:
        return AsyncBrowserResourceWithStreamingResponse(self._experimental.browser)

    @cached_property
    def job(self) -> AsyncJobResourceWithStreamingResponse:
        return AsyncJobResourceWithStreamingResponse(self._experimental.job)

    @cached_property
    def machine(self) -> AsyncMachineResourceWithStreamingResponse:
        return AsyncMachineResourceWithStreamingResponse(self._experimental.machine)

    @cached_property
    def media(self) -> AsyncMediaResourceWithStreamingResponse:
        return AsyncMediaResourceWithStreamingResponse(self._experimental.media)

    @cached_property
    def push(self) -> AsyncPushResourceWithStreamingResponse:
        return AsyncPushResourceWithStreamingResponse(self._experimental.push)

    @cached_property
    def secret(self) -> AsyncSecretResourceWithStreamingResponse:
        return AsyncSecretResourceWithStreamingResponse(self._experimental.secret)

    @cached_property
    def space(self) -> AsyncSpaceResourceWithStreamingResponse:
        return AsyncSpaceResourceWithStreamingResponse(self._experimental.space)
