# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable

import httpx

from ..._types import Body, Query, Headers, NoneType, NotGiven, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.experimental import (
    space_sync_params,
    space_write_params,
    space_subscribe_params,
    space_unsubscribe_params,
)
from ...types.shared_params.space_name import SpaceName
from ...types.shared_params.space_change import SpaceChange
from ...types.experimental.space_sync_response import SpaceSyncResponse
from ...types.experimental.space_write_response import SpaceWriteResponse

__all__ = ["SpaceResource", "AsyncSpaceResource"]


class SpaceResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SpaceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return SpaceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SpaceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return SpaceResourceWithStreamingResponse(self)

    def reset(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Replace the epoch, so every client's saved cursor becomes unusable and its next
        sync starts from a snapshot. A restored backup brings back its old epoch, and
        cursors issued after the backup would then get wrong deltas: after restoring
        one, call this before clients reconnect, and do not serve writes or subscribers
        until it has run. To follow a space, a client opens /api/event and reads its
        stream ID from server.connected, syncs with experimental.space.sync until no
        space has a `next` or is left without a page, then subscribes the stream with
        the saved cursor through experimental.space.subscribe and applies the stream's
        events in order. On experimental.space.resync it syncs and subscribes that space
        again; after a reconnect it subscribes again with its latest cursor.
        Experimental: may change without compatibility guarantees.
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            "/api/experimental/space/reset",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def subscribe(
        self,
        *,
        spaces: Iterable[space_subscribe_params.Space],
        stream: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Send 1 to 100 distinct spaces' changes to an open event stream, replacing any
        earlier subscription of those spaces on it: first the changes since each cursor
        as experimental.space.updated and experimental.space.deleted events in revision
        order, then every later change the same way, none missed or repeated. The
        catch-ups read at most 500 changes together, in request order: a space whose
        changes do not fit what is left, every space after they are used up, and one
        whose cursor is unusable get experimental.space.resync instead. To follow a
        space, a client opens /api/event and reads its stream ID from server.connected,
        syncs with experimental.space.sync until no space has a `next` or is left
        without a page, then subscribes the stream with the saved cursor through
        experimental.space.subscribe and applies the stream's events in order. On
        experimental.space.resync it syncs and subscribes that space again; after a
        reconnect it subscribes again with its latest cursor. Experimental: may change
        without compatibility guarantees.

        Args:
          stream: The stream ID from the stream's server.connected event.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            "/api/experimental/space/subscribe",
            body=maybe_transform(
                {
                    "spaces": spaces,
                    "stream": stream,
                },
                space_subscribe_params.SpaceSubscribeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def sync(
        self,
        *,
        spaces: Iterable[space_sync_params.Space],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SpaceSyncResponse:
        """
        Read one page for each of 1 to 100 distinct spaces, in request order, with at
        most 500 keys across all pages: a snapshot page, or a delta of the keys changed
        and deleted since the cursor. A delta whose deletions were purged comes back as
        a snapshot. Apply a delta page at once; apply a snapshot page's entries at once,
        and remove the keys none of the snapshot's pages held after its last one, the
        page without `next` or the one before a delta. Once the 500 keys are used up,
        the remaining spaces get no page: sync them again with the same cursor, together
        with the `next` of the pages that have one. To follow a space, a client opens
        /api/event and reads its stream ID from server.connected, syncs with
        experimental.space.sync until no space has a `next` or is left without a page,
        then subscribes the stream with the saved cursor through
        experimental.space.subscribe and applies the stream's events in order. On
        experimental.space.resync it syncs and subscribes that space again; after a
        reconnect it subscribes again with its latest cursor. Experimental: may change
        without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/space/sync",
            body=maybe_transform({"spaces": spaces}, space_sync_params.SpaceSyncParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SpaceSyncResponse,
        )

    def unsubscribe(
        self,
        *,
        spaces: Iterable[SpaceName],
        stream: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stop sending these 1 to 100 distinct spaces' changes to an open event stream,
        including a catch-up still going out. Spaces it does not follow are ignored. To
        follow a space, a client opens /api/event and reads its stream ID from
        server.connected, syncs with experimental.space.sync until no space has a `next`
        or is left without a page, then subscribes the stream with the saved cursor
        through experimental.space.subscribe and applies the stream's events in order.
        On experimental.space.resync it syncs and subscribes that space again; after a
        reconnect it subscribes again with its latest cursor. Experimental: may change
        without compatibility guarantees.

        Args:
          stream: The stream ID from the stream's server.connected event.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            "/api/experimental/space/unsubscribe",
            body=maybe_transform(
                {
                    "spaces": spaces,
                    "stream": stream,
                },
                space_unsubscribe_params.SpaceUnsubscribeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def write(
        self,
        *,
        changes: Iterable[SpaceChange],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SpaceWriteResponse:
        """
        Commit 1 to 1024 changes, across any spaces, in one transaction, their values at
        most 1 MiB of UTF-8 in total. A string value sets the space's key, replacing any
        previous value; null deletes it, and deleting an unset key changes nothing. In
        request order, each change that changes a key takes its space's next revision
        and goes to that space's subscribers as its own experimental.space.updated or
        experimental.space.deleted event, so a key that appears twice keeps its last
        value. Values are client-defined, such as JSON text, and sent back unchanged.
        Returns each space's revision after the write, in the order the spaces first
        appear. To follow a space, a client opens /api/event and reads its stream ID
        from server.connected, syncs with experimental.space.sync until no space has a
        `next` or is left without a page, then subscribes the stream with the saved
        cursor through experimental.space.subscribe and applies the stream's events in
        order. On experimental.space.resync it syncs and subscribes that space again;
        after a reconnect it subscribes again with its latest cursor. Experimental: may
        change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/space/write",
            body=maybe_transform({"changes": changes}, space_write_params.SpaceWriteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SpaceWriteResponse,
        )


class AsyncSpaceResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSpaceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncSpaceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSpaceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncSpaceResourceWithStreamingResponse(self)

    async def reset(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Replace the epoch, so every client's saved cursor becomes unusable and its next
        sync starts from a snapshot. A restored backup brings back its old epoch, and
        cursors issued after the backup would then get wrong deltas: after restoring
        one, call this before clients reconnect, and do not serve writes or subscribers
        until it has run. To follow a space, a client opens /api/event and reads its
        stream ID from server.connected, syncs with experimental.space.sync until no
        space has a `next` or is left without a page, then subscribes the stream with
        the saved cursor through experimental.space.subscribe and applies the stream's
        events in order. On experimental.space.resync it syncs and subscribes that space
        again; after a reconnect it subscribes again with its latest cursor.
        Experimental: may change without compatibility guarantees.
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            "/api/experimental/space/reset",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def subscribe(
        self,
        *,
        spaces: Iterable[space_subscribe_params.Space],
        stream: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Send 1 to 100 distinct spaces' changes to an open event stream, replacing any
        earlier subscription of those spaces on it: first the changes since each cursor
        as experimental.space.updated and experimental.space.deleted events in revision
        order, then every later change the same way, none missed or repeated. The
        catch-ups read at most 500 changes together, in request order: a space whose
        changes do not fit what is left, every space after they are used up, and one
        whose cursor is unusable get experimental.space.resync instead. To follow a
        space, a client opens /api/event and reads its stream ID from server.connected,
        syncs with experimental.space.sync until no space has a `next` or is left
        without a page, then subscribes the stream with the saved cursor through
        experimental.space.subscribe and applies the stream's events in order. On
        experimental.space.resync it syncs and subscribes that space again; after a
        reconnect it subscribes again with its latest cursor. Experimental: may change
        without compatibility guarantees.

        Args:
          stream: The stream ID from the stream's server.connected event.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            "/api/experimental/space/subscribe",
            body=await async_maybe_transform(
                {
                    "spaces": spaces,
                    "stream": stream,
                },
                space_subscribe_params.SpaceSubscribeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def sync(
        self,
        *,
        spaces: Iterable[space_sync_params.Space],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SpaceSyncResponse:
        """
        Read one page for each of 1 to 100 distinct spaces, in request order, with at
        most 500 keys across all pages: a snapshot page, or a delta of the keys changed
        and deleted since the cursor. A delta whose deletions were purged comes back as
        a snapshot. Apply a delta page at once; apply a snapshot page's entries at once,
        and remove the keys none of the snapshot's pages held after its last one, the
        page without `next` or the one before a delta. Once the 500 keys are used up,
        the remaining spaces get no page: sync them again with the same cursor, together
        with the `next` of the pages that have one. To follow a space, a client opens
        /api/event and reads its stream ID from server.connected, syncs with
        experimental.space.sync until no space has a `next` or is left without a page,
        then subscribes the stream with the saved cursor through
        experimental.space.subscribe and applies the stream's events in order. On
        experimental.space.resync it syncs and subscribes that space again; after a
        reconnect it subscribes again with its latest cursor. Experimental: may change
        without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/space/sync",
            body=await async_maybe_transform({"spaces": spaces}, space_sync_params.SpaceSyncParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SpaceSyncResponse,
        )

    async def unsubscribe(
        self,
        *,
        spaces: Iterable[SpaceName],
        stream: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stop sending these 1 to 100 distinct spaces' changes to an open event stream,
        including a catch-up still going out. Spaces it does not follow are ignored. To
        follow a space, a client opens /api/event and reads its stream ID from
        server.connected, syncs with experimental.space.sync until no space has a `next`
        or is left without a page, then subscribes the stream with the saved cursor
        through experimental.space.subscribe and applies the stream's events in order.
        On experimental.space.resync it syncs and subscribes that space again; after a
        reconnect it subscribes again with its latest cursor. Experimental: may change
        without compatibility guarantees.

        Args:
          stream: The stream ID from the stream's server.connected event.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            "/api/experimental/space/unsubscribe",
            body=await async_maybe_transform(
                {
                    "spaces": spaces,
                    "stream": stream,
                },
                space_unsubscribe_params.SpaceUnsubscribeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def write(
        self,
        *,
        changes: Iterable[SpaceChange],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SpaceWriteResponse:
        """
        Commit 1 to 1024 changes, across any spaces, in one transaction, their values at
        most 1 MiB of UTF-8 in total. A string value sets the space's key, replacing any
        previous value; null deletes it, and deleting an unset key changes nothing. In
        request order, each change that changes a key takes its space's next revision
        and goes to that space's subscribers as its own experimental.space.updated or
        experimental.space.deleted event, so a key that appears twice keeps its last
        value. Values are client-defined, such as JSON text, and sent back unchanged.
        Returns each space's revision after the write, in the order the spaces first
        appear. To follow a space, a client opens /api/event and reads its stream ID
        from server.connected, syncs with experimental.space.sync until no space has a
        `next` or is left without a page, then subscribes the stream with the saved
        cursor through experimental.space.subscribe and applies the stream's events in
        order. On experimental.space.resync it syncs and subscribes that space again;
        after a reconnect it subscribes again with its latest cursor. Experimental: may
        change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/space/write",
            body=await async_maybe_transform({"changes": changes}, space_write_params.SpaceWriteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SpaceWriteResponse,
        )


class SpaceResourceWithRawResponse:
    def __init__(self, space: SpaceResource) -> None:
        self._space = space

        self.reset = to_raw_response_wrapper(
            space.reset,
        )
        self.subscribe = to_raw_response_wrapper(
            space.subscribe,
        )
        self.sync = to_raw_response_wrapper(
            space.sync,
        )
        self.unsubscribe = to_raw_response_wrapper(
            space.unsubscribe,
        )
        self.write = to_raw_response_wrapper(
            space.write,
        )


class AsyncSpaceResourceWithRawResponse:
    def __init__(self, space: AsyncSpaceResource) -> None:
        self._space = space

        self.reset = async_to_raw_response_wrapper(
            space.reset,
        )
        self.subscribe = async_to_raw_response_wrapper(
            space.subscribe,
        )
        self.sync = async_to_raw_response_wrapper(
            space.sync,
        )
        self.unsubscribe = async_to_raw_response_wrapper(
            space.unsubscribe,
        )
        self.write = async_to_raw_response_wrapper(
            space.write,
        )


class SpaceResourceWithStreamingResponse:
    def __init__(self, space: SpaceResource) -> None:
        self._space = space

        self.reset = to_streamed_response_wrapper(
            space.reset,
        )
        self.subscribe = to_streamed_response_wrapper(
            space.subscribe,
        )
        self.sync = to_streamed_response_wrapper(
            space.sync,
        )
        self.unsubscribe = to_streamed_response_wrapper(
            space.unsubscribe,
        )
        self.write = to_streamed_response_wrapper(
            space.write,
        )


class AsyncSpaceResourceWithStreamingResponse:
    def __init__(self, space: AsyncSpaceResource) -> None:
        self._space = space

        self.reset = async_to_streamed_response_wrapper(
            space.reset,
        )
        self.subscribe = async_to_streamed_response_wrapper(
            space.subscribe,
        )
        self.sync = async_to_streamed_response_wrapper(
            space.sync,
        )
        self.unsubscribe = async_to_streamed_response_wrapper(
            space.unsubscribe,
        )
        self.write = async_to_streamed_response_wrapper(
            space.write,
        )
