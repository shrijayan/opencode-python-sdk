# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Type, Optional, cast

import httpx

from ..._files import read_file_content, async_read_file_content
from ..._types import (
    Body,
    Omit,
    Query,
    Headers,
    NoneType,
    NotGiven,
    BinaryTypes,
    FileContent,
    AsyncBinaryTypes,
    omit,
    not_given,
)
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import DataWrapper
from ...pagination import SyncCursorPage, AsyncCursorPage
from ..._base_client import AsyncPaginator, make_request_options
from ...types.experimental import blob_list_params, blob_create_params, blob_update_params
from ...types.shared.blob_info import BlobInfo
from ...types.shared_params.blob_id import BlobID
from ...types.shared_params.session_id import SessionID
from ...types.shared_params.blob_metadata import BlobMetadata
from ...types.shared_params.blob_list_cursor import BlobListCursor

__all__ = ["BlobResource", "AsyncBlobResource"]


class BlobResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BlobResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return BlobResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BlobResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return BlobResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        body: FileContent | BinaryTypes,
        name: Optional[str] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlobInfo:
        """
        Store the raw request body as a new blob. Its type is read from its first bytes,
        falling back to the request's content-type; an image's or video's size and a
        video's length are read from its headers. Experimental: may change without
        compatibility guarantees.

        Args:
          name: A display name, such as the file name.

          session_id: The session the blob belongs with. A label only: deleting the session keeps the
              blob.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Content-Type": "application/octet-stream", **(extra_headers or {})}
        return self._post(
            "/api/experimental/blob",
            content=read_file_content(body) if isinstance(body, os.PathLike) else body,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "name": name,
                        "session_id": session_id,
                    },
                    blob_create_params.BlobCreateParams,
                ),
                post_parser=DataWrapper[BlobInfo]._unwrapper,
            ),
            cast_to=cast(Type[BlobInfo], DataWrapper[BlobInfo]),
        )

    def update(
        self,
        blob_id: BlobID,
        *,
        metadata: Optional[BlobMetadata] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlobInfo:
        """
        Change a blob's name or metadata. Its bytes, and what was read from them, never
        change. Experimental: may change without compatibility guarantees.

        Args:
          metadata: Replaces the blob's metadata. At most 100 KB as JSON.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        return self._patch(
            path_template("/api/experimental/blob/{blob_id}", blob_id=blob_id),
            body=maybe_transform(
                {
                    "metadata": metadata,
                    "name": name,
                },
                blob_update_params.BlobUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[BlobInfo]._unwrapper,
            ),
            cast_to=cast(Type[BlobInfo], DataWrapper[BlobInfo]),
        )

    def list(
        self,
        *,
        cursor: Optional[BlobListCursor] | Omit = omit,
        limit: Optional[int] | Omit = omit,
        mime: Optional[str] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[BlobInfo]:
        """
        List stored blobs newest first, one session's or every blob, or those whose mime
        type starts with a prefix. Use cursor.next or cursor.previous to move through
        the pages. Experimental: may change without compatibility guarantees.

        Args:
          cursor: Opaque cursor from a previous page's cursor.next or cursor.previous. It carries
              that page's filter, so sessionID and mime are ignored.

          limit: Maximum number of blobs to return. Defaults to 50.

          mime: Only blobs whose mime type starts with this, matched case-sensitively: video/
              for every video, image/png for PNGs.

          session_id: Only blobs made in this session.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/experimental/blob",
            page=SyncCursorPage[BlobInfo],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "mime": mime,
                        "session_id": session_id,
                    },
                    blob_list_params.BlobListParams,
                ),
            ),
            model=cast(Any, BlobInfo),  # Union types cannot be passed in as arguments in the type system
        )

    def content(
        self,
        blob_id: BlobID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stream a stored blob's bytes, such as a generated video, with single byte Range,
        ETag and 304 Not Modified support. Experimental: may change without
        compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/api/experimental/blob/{blob_id}/content", blob_id=blob_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        blob_id: BlobID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlobInfo:
        """
        Read a stored blob's info. Its bytes are at /content. Experimental: may change
        without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        return self._get(
            path_template("/api/experimental/blob/{blob_id}", blob_id=blob_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[BlobInfo]._unwrapper,
            ),
            cast_to=cast(Type[BlobInfo], DataWrapper[BlobInfo]),
        )

    def remove(
        self,
        blob_id: BlobID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a blob and its bytes. Experimental: may change without compatibility
        guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/experimental/blob/{blob_id}", blob_id=blob_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncBlobResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncBlobResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncBlobResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBlobResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncBlobResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        body: FileContent | AsyncBinaryTypes,
        name: Optional[str] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlobInfo:
        """
        Store the raw request body as a new blob. Its type is read from its first bytes,
        falling back to the request's content-type; an image's or video's size and a
        video's length are read from its headers. Experimental: may change without
        compatibility guarantees.

        Args:
          name: A display name, such as the file name.

          session_id: The session the blob belongs with. A label only: deleting the session keeps the
              blob.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Content-Type": "application/octet-stream", **(extra_headers or {})}
        return await self._post(
            "/api/experimental/blob",
            content=await async_read_file_content(body) if isinstance(body, os.PathLike) else body,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "name": name,
                        "session_id": session_id,
                    },
                    blob_create_params.BlobCreateParams,
                ),
                post_parser=DataWrapper[BlobInfo]._unwrapper,
            ),
            cast_to=cast(Type[BlobInfo], DataWrapper[BlobInfo]),
        )

    async def update(
        self,
        blob_id: BlobID,
        *,
        metadata: Optional[BlobMetadata] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlobInfo:
        """
        Change a blob's name or metadata. Its bytes, and what was read from them, never
        change. Experimental: may change without compatibility guarantees.

        Args:
          metadata: Replaces the blob's metadata. At most 100 KB as JSON.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        return await self._patch(
            path_template("/api/experimental/blob/{blob_id}", blob_id=blob_id),
            body=await async_maybe_transform(
                {
                    "metadata": metadata,
                    "name": name,
                },
                blob_update_params.BlobUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[BlobInfo]._unwrapper,
            ),
            cast_to=cast(Type[BlobInfo], DataWrapper[BlobInfo]),
        )

    def list(
        self,
        *,
        cursor: Optional[BlobListCursor] | Omit = omit,
        limit: Optional[int] | Omit = omit,
        mime: Optional[str] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[BlobInfo, AsyncCursorPage[BlobInfo]]:
        """
        List stored blobs newest first, one session's or every blob, or those whose mime
        type starts with a prefix. Use cursor.next or cursor.previous to move through
        the pages. Experimental: may change without compatibility guarantees.

        Args:
          cursor: Opaque cursor from a previous page's cursor.next or cursor.previous. It carries
              that page's filter, so sessionID and mime are ignored.

          limit: Maximum number of blobs to return. Defaults to 50.

          mime: Only blobs whose mime type starts with this, matched case-sensitively: video/
              for every video, image/png for PNGs.

          session_id: Only blobs made in this session.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/experimental/blob",
            page=AsyncCursorPage[BlobInfo],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "mime": mime,
                        "session_id": session_id,
                    },
                    blob_list_params.BlobListParams,
                ),
            ),
            model=cast(Any, BlobInfo),  # Union types cannot be passed in as arguments in the type system
        )

    async def content(
        self,
        blob_id: BlobID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stream a stored blob's bytes, such as a generated video, with single byte Range,
        ETag and 304 Not Modified support. Experimental: may change without
        compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/api/experimental/blob/{blob_id}/content", blob_id=blob_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        blob_id: BlobID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlobInfo:
        """
        Read a stored blob's info. Its bytes are at /content. Experimental: may change
        without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        return await self._get(
            path_template("/api/experimental/blob/{blob_id}", blob_id=blob_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[BlobInfo]._unwrapper,
            ),
            cast_to=cast(Type[BlobInfo], DataWrapper[BlobInfo]),
        )

    async def remove(
        self,
        blob_id: BlobID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a blob and its bytes. Experimental: may change without compatibility
        guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not blob_id:
            raise ValueError(f"Expected a non-empty value for `blob_id` but received {blob_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/experimental/blob/{blob_id}", blob_id=blob_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class BlobResourceWithRawResponse:
    def __init__(self, blob: BlobResource) -> None:
        self._blob = blob

        self.create = to_raw_response_wrapper(
            blob.create,
        )
        self.update = to_raw_response_wrapper(
            blob.update,
        )
        self.list = to_raw_response_wrapper(
            blob.list,
        )
        self.content = to_raw_response_wrapper(
            blob.content,
        )
        self.get = to_raw_response_wrapper(
            blob.get,
        )
        self.remove = to_raw_response_wrapper(
            blob.remove,
        )


class AsyncBlobResourceWithRawResponse:
    def __init__(self, blob: AsyncBlobResource) -> None:
        self._blob = blob

        self.create = async_to_raw_response_wrapper(
            blob.create,
        )
        self.update = async_to_raw_response_wrapper(
            blob.update,
        )
        self.list = async_to_raw_response_wrapper(
            blob.list,
        )
        self.content = async_to_raw_response_wrapper(
            blob.content,
        )
        self.get = async_to_raw_response_wrapper(
            blob.get,
        )
        self.remove = async_to_raw_response_wrapper(
            blob.remove,
        )


class BlobResourceWithStreamingResponse:
    def __init__(self, blob: BlobResource) -> None:
        self._blob = blob

        self.create = to_streamed_response_wrapper(
            blob.create,
        )
        self.update = to_streamed_response_wrapper(
            blob.update,
        )
        self.list = to_streamed_response_wrapper(
            blob.list,
        )
        self.content = to_streamed_response_wrapper(
            blob.content,
        )
        self.get = to_streamed_response_wrapper(
            blob.get,
        )
        self.remove = to_streamed_response_wrapper(
            blob.remove,
        )


class AsyncBlobResourceWithStreamingResponse:
    def __init__(self, blob: AsyncBlobResource) -> None:
        self._blob = blob

        self.create = async_to_streamed_response_wrapper(
            blob.create,
        )
        self.update = async_to_streamed_response_wrapper(
            blob.update,
        )
        self.list = async_to_streamed_response_wrapper(
            blob.list,
        )
        self.content = async_to_streamed_response_wrapper(
            blob.content,
        )
        self.get = async_to_streamed_response_wrapper(
            blob.get,
        )
        self.remove = async_to_streamed_response_wrapper(
            blob.remove,
        )
