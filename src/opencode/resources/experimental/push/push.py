# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from .session import (
    SessionResource,
    AsyncSessionResource,
    SessionResourceWithRawResponse,
    AsyncSessionResourceWithRawResponse,
    SessionResourceWithStreamingResponse,
    AsyncSessionResourceWithStreamingResponse,
)
from .settings import (
    SettingsResource,
    AsyncSettingsResource,
    SettingsResourceWithRawResponse,
    AsyncSettingsResourceWithRawResponse,
    SettingsResourceWithStreamingResponse,
    AsyncSettingsResourceWithStreamingResponse,
)
from ...._types import Body, Query, Headers, NotGiven, not_given
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._wrappers import DataWrapper
from .device.device import (
    DeviceResource,
    AsyncDeviceResource,
    DeviceResourceWithRawResponse,
    AsyncDeviceResourceWithRawResponse,
    DeviceResourceWithStreamingResponse,
    AsyncDeviceResourceWithStreamingResponse,
)
from ...._base_client import make_request_options
from ....types.shared.push_info import PushInfo

__all__ = ["PushResource", "AsyncPushResource"]


class PushResource(SyncAPIResource):
    @cached_property
    def device(self) -> DeviceResource:
        return DeviceResource(self._client)

    @cached_property
    def session(self) -> SessionResource:
        return SessionResource(self._client)

    @cached_property
    def settings(self) -> SettingsResource:
        return SettingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> PushResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return PushResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PushResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return PushResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PushInfo:
        """
        List the registered phones with their choices, bells and pauses, the server-wide
        pause and the shared session bells. Never returns callback URLs or keys.
        Experimental: may change without compatibility guarantees.
        """
        return self._get(
            "/api/experimental/push",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PushInfo]._unwrapper,
            ),
            cast_to=cast(Type[PushInfo], DataWrapper[PushInfo]),
        )


class AsyncPushResource(AsyncAPIResource):
    @cached_property
    def device(self) -> AsyncDeviceResource:
        return AsyncDeviceResource(self._client)

    @cached_property
    def session(self) -> AsyncSessionResource:
        return AsyncSessionResource(self._client)

    @cached_property
    def settings(self) -> AsyncSettingsResource:
        return AsyncSettingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncPushResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncPushResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPushResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncPushResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PushInfo:
        """
        List the registered phones with their choices, bells and pauses, the server-wide
        pause and the shared session bells. Never returns callback URLs or keys.
        Experimental: may change without compatibility guarantees.
        """
        return await self._get(
            "/api/experimental/push",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PushInfo]._unwrapper,
            ),
            cast_to=cast(Type[PushInfo], DataWrapper[PushInfo]),
        )


class PushResourceWithRawResponse:
    def __init__(self, push: PushResource) -> None:
        self._push = push

        self.get = to_raw_response_wrapper(
            push.get,
        )

    @cached_property
    def device(self) -> DeviceResourceWithRawResponse:
        return DeviceResourceWithRawResponse(self._push.device)

    @cached_property
    def session(self) -> SessionResourceWithRawResponse:
        return SessionResourceWithRawResponse(self._push.session)

    @cached_property
    def settings(self) -> SettingsResourceWithRawResponse:
        return SettingsResourceWithRawResponse(self._push.settings)


class AsyncPushResourceWithRawResponse:
    def __init__(self, push: AsyncPushResource) -> None:
        self._push = push

        self.get = async_to_raw_response_wrapper(
            push.get,
        )

    @cached_property
    def device(self) -> AsyncDeviceResourceWithRawResponse:
        return AsyncDeviceResourceWithRawResponse(self._push.device)

    @cached_property
    def session(self) -> AsyncSessionResourceWithRawResponse:
        return AsyncSessionResourceWithRawResponse(self._push.session)

    @cached_property
    def settings(self) -> AsyncSettingsResourceWithRawResponse:
        return AsyncSettingsResourceWithRawResponse(self._push.settings)


class PushResourceWithStreamingResponse:
    def __init__(self, push: PushResource) -> None:
        self._push = push

        self.get = to_streamed_response_wrapper(
            push.get,
        )

    @cached_property
    def device(self) -> DeviceResourceWithStreamingResponse:
        return DeviceResourceWithStreamingResponse(self._push.device)

    @cached_property
    def session(self) -> SessionResourceWithStreamingResponse:
        return SessionResourceWithStreamingResponse(self._push.session)

    @cached_property
    def settings(self) -> SettingsResourceWithStreamingResponse:
        return SettingsResourceWithStreamingResponse(self._push.settings)


class AsyncPushResourceWithStreamingResponse:
    def __init__(self, push: AsyncPushResource) -> None:
        self._push = push

        self.get = async_to_streamed_response_wrapper(
            push.get,
        )

    @cached_property
    def device(self) -> AsyncDeviceResourceWithStreamingResponse:
        return AsyncDeviceResourceWithStreamingResponse(self._push.device)

    @cached_property
    def session(self) -> AsyncSessionResourceWithStreamingResponse:
        return AsyncSessionResourceWithStreamingResponse(self._push.session)

    @cached_property
    def settings(self) -> AsyncSettingsResourceWithStreamingResponse:
        return AsyncSettingsResourceWithStreamingResponse(self._push.settings)
