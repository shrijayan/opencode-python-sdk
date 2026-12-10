# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Iterable, Optional, cast

import httpx

from .file import (
    FileResource,
    AsyncFileResource,
    FileResourceWithRawResponse,
    AsyncFileResourceWithRawResponse,
    FileResourceWithStreamingResponse,
    AsyncFileResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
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
from ....types.experimental import machine_add_params, machine_update_params
from ....types.shared.machine_invite import MachineInvite
from ....types.shared_params.machine_reach import MachineReach
from ....types.shared.machine_update_result import MachineUpdateResult
from ....types.shared_params.machine_update_mode import MachineUpdateMode
from ....types.experimental.machine_list_response import MachineListResponse

__all__ = ["MachineResource", "AsyncMachineResource"]


class MachineResource(SyncAPIResource):
    @cached_property
    def file(self) -> FileResource:
        return FileResource(self._client)

    @cached_property
    def with_raw_response(self) -> MachineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return MachineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MachineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return MachineResourceWithStreamingResponse(self)

    def update(
        self,
        name: str,
        *,
        mode: MachineUpdateMode | Omit = omit,
        version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineUpdateResult:
        """
        Ask an online machine's worker to update itself to a version, fetched and
        verified from its own update source, and return its first answer. `drain` (the
        default) waits for running commands and port forwards to finish; `force` stops
        them. The machine lists the new version once it reconnects. An invalid version
        is a 400 InvalidRequestError, a worker that refuses is a 409 ConflictError, and
        an offline machine or one that does not answer is a 503 ServiceUnavailableError.
        Behind the machines flag. Experimental: may change without compatibility
        guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            path_template("/api/experimental/machine/{name}/update", name=name),
            body=maybe_transform(
                {
                    "mode": mode,
                    "version": version,
                },
                machine_update_params.MachineUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[MachineUpdateResult]._unwrapper,
            ),
            cast_to=cast(Type[MachineUpdateResult], DataWrapper[MachineUpdateResult]),
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineListResponse:
        """
        List known machines and the status of each. Behind the machines flag.
        Experimental: may change without compatibility guarantees.
        """
        return self._get(
            "/api/experimental/machine",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[MachineListResponse]._unwrapper,
            ),
            cast_to=cast(Type[MachineListResponse], DataWrapper[MachineListResponse]),
        )

    def add(
        self,
        *,
        name: str,
        reach: Iterable[MachineReach],
        replace: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineInvite:
        """
        Add a machine by name if it does not exist, then create a single-use join string
        carrying the given reach addresses. Behind the machines flag. Experimental: may
        change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/machine",
            body=maybe_transform(
                {
                    "name": name,
                    "reach": reach,
                    "replace": replace,
                },
                machine_add_params.MachineAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[MachineInvite]._unwrapper,
            ),
            cast_to=cast(Type[MachineInvite], DataWrapper[MachineInvite]),
        )

    def remove(
        self,
        name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Forget a machine by name, closing any live link and revoking its key. Behind the
        machines flag. Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/experimental/machine/{name}", name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncMachineResource(AsyncAPIResource):
    @cached_property
    def file(self) -> AsyncFileResource:
        return AsyncFileResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncMachineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncMachineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMachineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncMachineResourceWithStreamingResponse(self)

    async def update(
        self,
        name: str,
        *,
        mode: MachineUpdateMode | Omit = omit,
        version: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineUpdateResult:
        """
        Ask an online machine's worker to update itself to a version, fetched and
        verified from its own update source, and return its first answer. `drain` (the
        default) waits for running commands and port forwards to finish; `force` stops
        them. The machine lists the new version once it reconnects. An invalid version
        is a 400 InvalidRequestError, a worker that refuses is a 409 ConflictError, and
        an offline machine or one that does not answer is a 503 ServiceUnavailableError.
        Behind the machines flag. Experimental: may change without compatibility
        guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            path_template("/api/experimental/machine/{name}/update", name=name),
            body=await async_maybe_transform(
                {
                    "mode": mode,
                    "version": version,
                },
                machine_update_params.MachineUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[MachineUpdateResult]._unwrapper,
            ),
            cast_to=cast(Type[MachineUpdateResult], DataWrapper[MachineUpdateResult]),
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineListResponse:
        """
        List known machines and the status of each. Behind the machines flag.
        Experimental: may change without compatibility guarantees.
        """
        return await self._get(
            "/api/experimental/machine",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[MachineListResponse]._unwrapper,
            ),
            cast_to=cast(Type[MachineListResponse], DataWrapper[MachineListResponse]),
        )

    async def add(
        self,
        *,
        name: str,
        reach: Iterable[MachineReach],
        replace: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MachineInvite:
        """
        Add a machine by name if it does not exist, then create a single-use join string
        carrying the given reach addresses. Behind the machines flag. Experimental: may
        change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/machine",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "reach": reach,
                    "replace": replace,
                },
                machine_add_params.MachineAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[MachineInvite]._unwrapper,
            ),
            cast_to=cast(Type[MachineInvite], DataWrapper[MachineInvite]),
        )

    async def remove(
        self,
        name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Forget a machine by name, closing any live link and revoking its key. Behind the
        machines flag. Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/experimental/machine/{name}", name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class MachineResourceWithRawResponse:
    def __init__(self, machine: MachineResource) -> None:
        self._machine = machine

        self.update = to_raw_response_wrapper(
            machine.update,
        )
        self.list = to_raw_response_wrapper(
            machine.list,
        )
        self.add = to_raw_response_wrapper(
            machine.add,
        )
        self.remove = to_raw_response_wrapper(
            machine.remove,
        )

    @cached_property
    def file(self) -> FileResourceWithRawResponse:
        return FileResourceWithRawResponse(self._machine.file)


class AsyncMachineResourceWithRawResponse:
    def __init__(self, machine: AsyncMachineResource) -> None:
        self._machine = machine

        self.update = async_to_raw_response_wrapper(
            machine.update,
        )
        self.list = async_to_raw_response_wrapper(
            machine.list,
        )
        self.add = async_to_raw_response_wrapper(
            machine.add,
        )
        self.remove = async_to_raw_response_wrapper(
            machine.remove,
        )

    @cached_property
    def file(self) -> AsyncFileResourceWithRawResponse:
        return AsyncFileResourceWithRawResponse(self._machine.file)


class MachineResourceWithStreamingResponse:
    def __init__(self, machine: MachineResource) -> None:
        self._machine = machine

        self.update = to_streamed_response_wrapper(
            machine.update,
        )
        self.list = to_streamed_response_wrapper(
            machine.list,
        )
        self.add = to_streamed_response_wrapper(
            machine.add,
        )
        self.remove = to_streamed_response_wrapper(
            machine.remove,
        )

    @cached_property
    def file(self) -> FileResourceWithStreamingResponse:
        return FileResourceWithStreamingResponse(self._machine.file)


class AsyncMachineResourceWithStreamingResponse:
    def __init__(self, machine: AsyncMachineResource) -> None:
        self._machine = machine

        self.update = async_to_streamed_response_wrapper(
            machine.update,
        )
        self.list = async_to_streamed_response_wrapper(
            machine.list,
        )
        self.add = async_to_streamed_response_wrapper(
            machine.add,
        )
        self.remove = async_to_streamed_response_wrapper(
            machine.remove,
        )

    @cached_property
    def file(self) -> AsyncFileResourceWithStreamingResponse:
        return AsyncFileResourceWithStreamingResponse(self._machine.file)
