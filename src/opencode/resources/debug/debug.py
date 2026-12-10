# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ...types import debug_heap_dump_params
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from .location import (
    LocationResource,
    AsyncLocationResource,
    LocationResourceWithRawResponse,
    AsyncLocationResourceWithRawResponse,
    LocationResourceWithStreamingResponse,
    AsyncLocationResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.debug_heap_dump_response import DebugHeapDumpResponse

__all__ = ["DebugResource", "AsyncDebugResource"]


class DebugResource(SyncAPIResource):
    @cached_property
    def location(self) -> LocationResource:
        return LocationResource(self._client)

    @cached_property
    def with_raw_response(self) -> DebugResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return DebugResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DebugResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return DebugResourceWithStreamingResponse(self)

    def heap_dump(
        self,
        *,
        directory: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DebugHeapDumpResponse:
        """
        Write a JavaScript heap snapshot of the server process into its log directory,
        or the requested directory, and return the server-local path once the file is
        complete. Pauses the server while the heap serializes and can temporarily
        increase its memory use. The snapshot can contain credentials, prompts, and file
        contents.

        Args:
          directory: Absolute server-local directory to write the snapshot into, created when
              missing. Defaults to the server's log directory.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/debug/heap-dump",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"directory": directory}, debug_heap_dump_params.DebugHeapDumpParams),
            ),
            cast_to=DebugHeapDumpResponse,
        )


class AsyncDebugResource(AsyncAPIResource):
    @cached_property
    def location(self) -> AsyncLocationResource:
        return AsyncLocationResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDebugResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncDebugResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDebugResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncDebugResourceWithStreamingResponse(self)

    async def heap_dump(
        self,
        *,
        directory: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DebugHeapDumpResponse:
        """
        Write a JavaScript heap snapshot of the server process into its log directory,
        or the requested directory, and return the server-local path once the file is
        complete. Pauses the server while the heap serializes and can temporarily
        increase its memory use. The snapshot can contain credentials, prompts, and file
        contents.

        Args:
          directory: Absolute server-local directory to write the snapshot into, created when
              missing. Defaults to the server's log directory.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/debug/heap-dump",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"directory": directory}, debug_heap_dump_params.DebugHeapDumpParams),
            ),
            cast_to=DebugHeapDumpResponse,
        )


class DebugResourceWithRawResponse:
    def __init__(self, debug: DebugResource) -> None:
        self._debug = debug

        self.heap_dump = to_raw_response_wrapper(
            debug.heap_dump,
        )

    @cached_property
    def location(self) -> LocationResourceWithRawResponse:
        return LocationResourceWithRawResponse(self._debug.location)


class AsyncDebugResourceWithRawResponse:
    def __init__(self, debug: AsyncDebugResource) -> None:
        self._debug = debug

        self.heap_dump = async_to_raw_response_wrapper(
            debug.heap_dump,
        )

    @cached_property
    def location(self) -> AsyncLocationResourceWithRawResponse:
        return AsyncLocationResourceWithRawResponse(self._debug.location)


class DebugResourceWithStreamingResponse:
    def __init__(self, debug: DebugResource) -> None:
        self._debug = debug

        self.heap_dump = to_streamed_response_wrapper(
            debug.heap_dump,
        )

    @cached_property
    def location(self) -> LocationResourceWithStreamingResponse:
        return LocationResourceWithStreamingResponse(self._debug.location)


class AsyncDebugResourceWithStreamingResponse:
    def __init__(self, debug: AsyncDebugResource) -> None:
        self._debug = debug

        self.heap_dump = async_to_streamed_response_wrapper(
            debug.heap_dump,
        )

    @cached_property
    def location(self) -> AsyncLocationResourceWithStreamingResponse:
        return AsyncLocationResourceWithStreamingResponse(self._debug.location)
