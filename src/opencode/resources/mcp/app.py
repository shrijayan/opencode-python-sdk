# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.mcp import app_call_params, app_resource_params
from ..._base_client import make_request_options
from ...types.mcp.app_call_response import AppCallResponse
from ...types.shared_params.session_id import SessionID
from ...types.mcp.app_resource_response import AppResourceResponse

__all__ = ["AppResource", "AsyncAppResource"]


class AppResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AppResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AppResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AppResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AppResourceWithStreamingResponse(self)

    def call(
        self,
        server: str,
        *,
        name: str,
        session_id: SessionID,
        arguments: Optional[Dict[str, object]] | Omit = omit,
        location: Optional[app_call_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppCallResponse:
        """
        Call a tool of an MCP server for its MCP App's view shown in a Session, asking
        for permission as the model's call of the tool would. Only tools the server lets
        its app call run; a failed call returns a result with isError. Requires the
        mcp_apps flag. Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not server:
            raise ValueError(f"Expected a non-empty value for `server` but received {server!r}")
        return self._post(
            path_template("/api/experimental/mcp/{server}/app/call", server=server),
            body=maybe_transform(
                {
                    "name": name,
                    "session_id": session_id,
                    "arguments": arguments,
                },
                app_call_params.AppCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, app_call_params.AppCallParams),
            ),
            cast_to=AppCallResponse,
        )

    def resource(
        self,
        server: str,
        *,
        session_id: SessionID,
        uri: str,
        location: Optional[app_resource_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppResourceResponse:
        """
        Read a resource of an MCP server for its MCP App's view shown in a Session, such
        as the view's own ui:// document. Resources other than ui:// ones are asked for
        as the read_mcp_resource tool asks. Requires the mcp_apps flag. Experimental:
        may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not server:
            raise ValueError(f"Expected a non-empty value for `server` but received {server!r}")
        return self._post(
            path_template("/api/experimental/mcp/{server}/app/resource", server=server),
            body=maybe_transform(
                {
                    "session_id": session_id,
                    "uri": uri,
                },
                app_resource_params.AppResourceParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, app_resource_params.AppResourceParams),
            ),
            cast_to=AppResourceResponse,
        )


class AsyncAppResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAppResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncAppResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAppResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncAppResourceWithStreamingResponse(self)

    async def call(
        self,
        server: str,
        *,
        name: str,
        session_id: SessionID,
        arguments: Optional[Dict[str, object]] | Omit = omit,
        location: Optional[app_call_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppCallResponse:
        """
        Call a tool of an MCP server for its MCP App's view shown in a Session, asking
        for permission as the model's call of the tool would. Only tools the server lets
        its app call run; a failed call returns a result with isError. Requires the
        mcp_apps flag. Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not server:
            raise ValueError(f"Expected a non-empty value for `server` but received {server!r}")
        return await self._post(
            path_template("/api/experimental/mcp/{server}/app/call", server=server),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "session_id": session_id,
                    "arguments": arguments,
                },
                app_call_params.AppCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, app_call_params.AppCallParams),
            ),
            cast_to=AppCallResponse,
        )

    async def resource(
        self,
        server: str,
        *,
        session_id: SessionID,
        uri: str,
        location: Optional[app_resource_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppResourceResponse:
        """
        Read a resource of an MCP server for its MCP App's view shown in a Session, such
        as the view's own ui:// document. Resources other than ui:// ones are asked for
        as the read_mcp_resource tool asks. Requires the mcp_apps flag. Experimental:
        may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not server:
            raise ValueError(f"Expected a non-empty value for `server` but received {server!r}")
        return await self._post(
            path_template("/api/experimental/mcp/{server}/app/resource", server=server),
            body=await async_maybe_transform(
                {
                    "session_id": session_id,
                    "uri": uri,
                },
                app_resource_params.AppResourceParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, app_resource_params.AppResourceParams),
            ),
            cast_to=AppResourceResponse,
        )


class AppResourceWithRawResponse:
    def __init__(self, app: AppResource) -> None:
        self._app = app

        self.call = to_raw_response_wrapper(
            app.call,
        )
        self.resource = to_raw_response_wrapper(
            app.resource,
        )


class AsyncAppResourceWithRawResponse:
    def __init__(self, app: AsyncAppResource) -> None:
        self._app = app

        self.call = async_to_raw_response_wrapper(
            app.call,
        )
        self.resource = async_to_raw_response_wrapper(
            app.resource,
        )


class AppResourceWithStreamingResponse:
    def __init__(self, app: AppResource) -> None:
        self._app = app

        self.call = to_streamed_response_wrapper(
            app.call,
        )
        self.resource = to_streamed_response_wrapper(
            app.resource,
        )


class AsyncAppResourceWithStreamingResponse:
    def __init__(self, app: AsyncAppResource) -> None:
        self._app = app

        self.call = async_to_streamed_response_wrapper(
            app.call,
        )
        self.resource = async_to_streamed_response_wrapper(
            app.resource,
        )
