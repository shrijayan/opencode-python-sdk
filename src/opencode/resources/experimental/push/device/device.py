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
from ....._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._wrappers import DataWrapper
from ....._base_client import make_request_options
from .....types.experimental.push import device_update_params, device_register_params
from .....types.shared.push_device import PushDevice
from .....types.shared.push_registered import PushRegistered
from .....types.shared_params.push_platform import PushPlatform
from .....types.shared_params.push_device_id import PushDeviceID
from .....types.shared_params.push_device_settings import PushDeviceSettings

__all__ = ["DeviceResource", "AsyncDeviceResource"]


class DeviceResource(SyncAPIResource):
    @cached_property
    def session(self) -> SessionResource:
        return SessionResource(self._client)

    @cached_property
    def with_raw_response(self) -> DeviceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return DeviceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DeviceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return DeviceResourceWithStreamingResponse(self)

    def update(
        self,
        device_id: PushDeviceID,
        *,
        paused: bool | Omit = omit,
        settings: PushDeviceSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PushDevice:
        """
        Pause or resume notifications to one phone, or change the level it gets by
        default. Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._patch(
            path_template("/api/experimental/push/device/{device_id}", device_id=device_id),
            body=maybe_transform(
                {
                    "paused": paused,
                    "settings": settings,
                },
                device_update_params.DeviceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PushDevice]._unwrapper,
            ),
            cast_to=cast(Type[PushDevice], DataWrapper[PushDevice]),
        )

    def register(
        self,
        device_id: PushDeviceID,
        *,
        callback_url: str,
        expires_at: int,
        name: str,
        platform: PushPlatform,
        public_key: str,
        settings: PushDeviceSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PushRegistered:
        """
        Register or renew a phone's relay callback URL and public key, and answer with
        the server's public key for it. Keeps the phone's pause, session bells and,
        unless given, its level. Experimental: may change without compatibility
        guarantees.

        Args:
          expires_at: Milliseconds since the Unix epoch

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._put(
            path_template("/api/experimental/push/device/{device_id}", device_id=device_id),
            body=maybe_transform(
                {
                    "callback_url": callback_url,
                    "expires_at": expires_at,
                    "name": name,
                    "platform": platform,
                    "public_key": public_key,
                    "settings": settings,
                },
                device_register_params.DeviceRegisterParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PushRegistered]._unwrapper,
            ),
            cast_to=cast(Type[PushRegistered], DataWrapper[PushRegistered]),
        )

    def remove(
        self,
        device_id: PushDeviceID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stop sending notifications to a phone. Experimental: may change without
        compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/experimental/push/device/{device_id}", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncDeviceResource(AsyncAPIResource):
    @cached_property
    def session(self) -> AsyncSessionResource:
        return AsyncSessionResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDeviceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncDeviceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDeviceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncDeviceResourceWithStreamingResponse(self)

    async def update(
        self,
        device_id: PushDeviceID,
        *,
        paused: bool | Omit = omit,
        settings: PushDeviceSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PushDevice:
        """
        Pause or resume notifications to one phone, or change the level it gets by
        default. Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._patch(
            path_template("/api/experimental/push/device/{device_id}", device_id=device_id),
            body=await async_maybe_transform(
                {
                    "paused": paused,
                    "settings": settings,
                },
                device_update_params.DeviceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PushDevice]._unwrapper,
            ),
            cast_to=cast(Type[PushDevice], DataWrapper[PushDevice]),
        )

    async def register(
        self,
        device_id: PushDeviceID,
        *,
        callback_url: str,
        expires_at: int,
        name: str,
        platform: PushPlatform,
        public_key: str,
        settings: PushDeviceSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PushRegistered:
        """
        Register or renew a phone's relay callback URL and public key, and answer with
        the server's public key for it. Keeps the phone's pause, session bells and,
        unless given, its level. Experimental: may change without compatibility
        guarantees.

        Args:
          expires_at: Milliseconds since the Unix epoch

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._put(
            path_template("/api/experimental/push/device/{device_id}", device_id=device_id),
            body=await async_maybe_transform(
                {
                    "callback_url": callback_url,
                    "expires_at": expires_at,
                    "name": name,
                    "platform": platform,
                    "public_key": public_key,
                    "settings": settings,
                },
                device_register_params.DeviceRegisterParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PushRegistered]._unwrapper,
            ),
            cast_to=cast(Type[PushRegistered], DataWrapper[PushRegistered]),
        )

    async def remove(
        self,
        device_id: PushDeviceID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stop sending notifications to a phone. Experimental: may change without
        compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/experimental/push/device/{device_id}", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class DeviceResourceWithRawResponse:
    def __init__(self, device: DeviceResource) -> None:
        self._device = device

        self.update = to_raw_response_wrapper(
            device.update,
        )
        self.register = to_raw_response_wrapper(
            device.register,
        )
        self.remove = to_raw_response_wrapper(
            device.remove,
        )

    @cached_property
    def session(self) -> SessionResourceWithRawResponse:
        return SessionResourceWithRawResponse(self._device.session)


class AsyncDeviceResourceWithRawResponse:
    def __init__(self, device: AsyncDeviceResource) -> None:
        self._device = device

        self.update = async_to_raw_response_wrapper(
            device.update,
        )
        self.register = async_to_raw_response_wrapper(
            device.register,
        )
        self.remove = async_to_raw_response_wrapper(
            device.remove,
        )

    @cached_property
    def session(self) -> AsyncSessionResourceWithRawResponse:
        return AsyncSessionResourceWithRawResponse(self._device.session)


class DeviceResourceWithStreamingResponse:
    def __init__(self, device: DeviceResource) -> None:
        self._device = device

        self.update = to_streamed_response_wrapper(
            device.update,
        )
        self.register = to_streamed_response_wrapper(
            device.register,
        )
        self.remove = to_streamed_response_wrapper(
            device.remove,
        )

    @cached_property
    def session(self) -> SessionResourceWithStreamingResponse:
        return SessionResourceWithStreamingResponse(self._device.session)


class AsyncDeviceResourceWithStreamingResponse:
    def __init__(self, device: AsyncDeviceResource) -> None:
        self._device = device

        self.update = async_to_streamed_response_wrapper(
            device.update,
        )
        self.register = async_to_streamed_response_wrapper(
            device.register,
        )
        self.remove = async_to_streamed_response_wrapper(
            device.remove,
        )

    @cached_property
    def session(self) -> AsyncSessionResourceWithStreamingResponse:
        return AsyncSessionResourceWithStreamingResponse(self._device.session)
