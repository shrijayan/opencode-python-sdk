# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast

import httpx

from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ...._utils import maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._wrappers import DataWrapper
from ...._base_client import make_request_options
from ....types.experimental.machine import file_list_params, file_read_params, file_ticket_params
from ....types.shared.machine_file_ticket import MachineFileTicket
from ....types.experimental.machine.file_list_response import FileListResponse

__all__ = ["FileResource", "AsyncFileResource"]


class FileResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> FileResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return FileResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FileResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return FileResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        path: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileListResponse:
        """
        List the files and directories directly in a directory on a paired machine or in
        a workspace, directories first. A symlink is listed as what it points to, and a
        dangling one is left out. Errors as in file.read. Behind the machines flag.
        Experimental: may change without compatibility guarantees.

        Args:
          path: A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
              `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/experimental/machine/file/list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"path": path}, file_list_params.FileListParams),
                post_parser=DataWrapper[FileListResponse]._unwrapper,
            ),
            cast_to=cast(Type[FileListResponse], DataWrapper[FileListResponse]),
        )

    def read(
        self,
        *,
        path: str,
        ticket: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stream one file on a paired machine or in a workspace with the same ETag,
        Last-Modified and single-range support as fs.read. A workspace is woken by the
        read. A relative path is a 400 InvalidRequestError, a ticket that is invalid,
        expired or for another path a 401 UnauthorizedError, a file the machine may not
        open a 403 ForbiddenError, an unknown machine or workspace or a missing file a
        404, any other refusal by the machine a 409 ConflictError with its reason, and
        an offline machine or a workspace that cannot be woken a 503
        ServiceUnavailableError. Behind the machines flag. Experimental: may change
        without compatibility guarantees.

        Args:
          path: A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
              `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            "/api/experimental/machine/file/read",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "path": path,
                        "ticket": ticket,
                    },
                    file_read_params.FileReadParams,
                ),
            ),
            cast_to=NoneType,
        )

    def ticket(
        self,
        *,
        path: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineFileTicket:
        """
        Create a read URL for one machine path that media elements can load without
        credentials. With a server password it carries a ticket valid for an hour,
        across any number of range requests, for that exact path only; changing the
        password revokes it. A path that is not a machine path is a 400
        InvalidRequestError; the machine need not be online. Behind the machines flag.
        Experimental: may change without compatibility guarantees.

        Args:
          path: A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
              `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/machine/file/ticket",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"path": path}, file_ticket_params.FileTicketParams),
                post_parser=DataWrapper[MachineFileTicket]._unwrapper,
            ),
            cast_to=cast(Type[MachineFileTicket], DataWrapper[MachineFileTicket]),
        )


class AsyncFileResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncFileResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncFileResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFileResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncFileResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        path: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileListResponse:
        """
        List the files and directories directly in a directory on a paired machine or in
        a workspace, directories first. A symlink is listed as what it points to, and a
        dangling one is left out. Errors as in file.read. Behind the machines flag.
        Experimental: may change without compatibility guarantees.

        Args:
          path: A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
              `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/experimental/machine/file/list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"path": path}, file_list_params.FileListParams),
                post_parser=DataWrapper[FileListResponse]._unwrapper,
            ),
            cast_to=cast(Type[FileListResponse], DataWrapper[FileListResponse]),
        )

    async def read(
        self,
        *,
        path: str,
        ticket: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stream one file on a paired machine or in a workspace with the same ETag,
        Last-Modified and single-range support as fs.read. A workspace is woken by the
        read. A relative path is a 400 InvalidRequestError, a ticket that is invalid,
        expired or for another path a 401 UnauthorizedError, a file the machine may not
        open a 403 ForbiddenError, an unknown machine or workspace or a missing file a
        404, any other refusal by the machine a 409 ConflictError with its reason, and
        an offline machine or a workspace that cannot be woken a 503
        ServiceUnavailableError. Behind the machines flag. Experimental: may change
        without compatibility guarantees.

        Args:
          path: A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
              `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            "/api/experimental/machine/file/read",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "path": path,
                        "ticket": ticket,
                    },
                    file_read_params.FileReadParams,
                ),
            ),
            cast_to=NoneType,
        )

    async def ticket(
        self,
        *,
        path: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineFileTicket:
        """
        Create a read URL for one machine path that media elements can load without
        credentials. With a server password it carries a ticket valid for an hour,
        across any number of range requests, for that exact path only; changing the
        password revokes it. A path that is not a machine path is a 400
        InvalidRequestError; the machine need not be online. Behind the machines flag.
        Experimental: may change without compatibility guarantees.

        Args:
          path: A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
              `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/machine/file/ticket",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"path": path}, file_ticket_params.FileTicketParams),
                post_parser=DataWrapper[MachineFileTicket]._unwrapper,
            ),
            cast_to=cast(Type[MachineFileTicket], DataWrapper[MachineFileTicket]),
        )


class FileResourceWithRawResponse:
    def __init__(self, file: FileResource) -> None:
        self._file = file

        self.list = to_raw_response_wrapper(
            file.list,
        )
        self.read = to_raw_response_wrapper(
            file.read,
        )
        self.ticket = to_raw_response_wrapper(
            file.ticket,
        )


class AsyncFileResourceWithRawResponse:
    def __init__(self, file: AsyncFileResource) -> None:
        self._file = file

        self.list = async_to_raw_response_wrapper(
            file.list,
        )
        self.read = async_to_raw_response_wrapper(
            file.read,
        )
        self.ticket = async_to_raw_response_wrapper(
            file.ticket,
        )


class FileResourceWithStreamingResponse:
    def __init__(self, file: FileResource) -> None:
        self._file = file

        self.list = to_streamed_response_wrapper(
            file.list,
        )
        self.read = to_streamed_response_wrapper(
            file.read,
        )
        self.ticket = to_streamed_response_wrapper(
            file.ticket,
        )


class AsyncFileResourceWithStreamingResponse:
    def __init__(self, file: AsyncFileResource) -> None:
        self._file = file

        self.list = async_to_streamed_response_wrapper(
            file.list,
        )
        self.read = async_to_streamed_response_wrapper(
            file.read,
        )
        self.ticket = async_to_streamed_response_wrapper(
            file.ticket,
        )
