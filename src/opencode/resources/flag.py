# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import flag_get_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.flag_get_response import FlagGetResponse

__all__ = ["FlagResource", "AsyncFlagResource"]


class FlagResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> FlagResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return FlagResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FlagResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return FlagResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        location: Optional[flag_get_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlagGetResponse:
        """
        Experimental. Return the resolved feature flags the location's clients may act
        on, keyed by flag name. Flags not listed are off.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/experimental/flag",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, flag_get_params.FlagGetParams),
            ),
            cast_to=FlagGetResponse,
        )


class AsyncFlagResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncFlagResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncFlagResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFlagResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncFlagResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        location: Optional[flag_get_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlagGetResponse:
        """
        Experimental. Return the resolved feature flags the location's clients may act
        on, keyed by flag name. Flags not listed are off.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/experimental/flag",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, flag_get_params.FlagGetParams),
            ),
            cast_to=FlagGetResponse,
        )


class FlagResourceWithRawResponse:
    def __init__(self, flag: FlagResource) -> None:
        self._flag = flag

        self.get = to_raw_response_wrapper(
            flag.get,
        )


class AsyncFlagResourceWithRawResponse:
    def __init__(self, flag: AsyncFlagResource) -> None:
        self._flag = flag

        self.get = async_to_raw_response_wrapper(
            flag.get,
        )


class FlagResourceWithStreamingResponse:
    def __init__(self, flag: FlagResource) -> None:
        self._flag = flag

        self.get = to_streamed_response_wrapper(
            flag.get,
        )


class AsyncFlagResourceWithStreamingResponse:
    def __init__(self, flag: AsyncFlagResource) -> None:
        self._flag = flag

        self.get = async_to_streamed_response_wrapper(
            flag.get,
        )
