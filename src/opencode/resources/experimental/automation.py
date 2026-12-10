# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ..._base_client import make_request_options
from ...types.experimental import automation_list_params, automation_create_params
from ...types.shared.automation_info import AutomationInfo
from ...types.shared_params.session_id import SessionID
from ...types.shared_params.automation_id import AutomationID
from ...types.shared_params.automation_trigger import AutomationTrigger
from ...types.experimental.automation_list_response import AutomationListResponse
from ...types.shared_params.automation_action_input import AutomationActionInput

__all__ = ["AutomationResource", "AsyncAutomationResource"]


class AutomationResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AutomationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AutomationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AutomationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AutomationResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        action: AutomationActionInput,
        name: str,
        trigger: AutomationTrigger,
        directory: str | Omit = omit,
        expires: str | Omit = omit,
        session_id: SessionID | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Create an automation that sends a prompt, runs a Code Mode program, or runs a
        shell command at a time, every interval, or on a cron. Creating an MCP event
        watch requires the automation_create tool in a local session; a session ID over
        HTTP is not a watch authorization. Experimental: may change without
        compatibility guarantees. Set automations to false in the directory's config to
        disable access.

        Args:
          action: What it does: { type: "prompt", prompt, to? } sends a prompt; { type: "code",
              code, args? } runs Code Mode; { type: "shell", command } runs a fixed shell
              command.

          name: A short label shown in lists.

          trigger: When it runs: { type: "at", at: "in 20 minutes" | "2026-10-27T09:00" }, { type:
              "every", every: "1 hour" } or { type: "cron", cron: "0 9 * * 1-5" }, each with
              an optional tz. Or { type: "event", server, event, args? } for a connected MCP
              server advertising push delivery.

          directory: Where it runs when there is no Session. Defaults to the server user's home
              folder.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/automation",
            body=maybe_transform(
                {
                    "action": action,
                    "name": name,
                    "trigger": trigger,
                    "directory": directory,
                    "expires": expires,
                    "session_id": session_id,
                },
                automation_create_params.AutomationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    def list(
        self,
        *,
        directory: Optional[str] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationListResponse:
        """
        List automations, oldest first. Experimental: may change without compatibility
        guarantees. Set automations to false in the directory's config to disable
        access.

        Args:
          directory: Only automations in the project that owns this directory.

          session_id: Only automations created by this Session.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/experimental/automation",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "directory": directory,
                        "session_id": session_id,
                    },
                    automation_list_params.AutomationListParams,
                ),
                post_parser=DataWrapper[AutomationListResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationListResponse], DataWrapper[AutomationListResponse]),
        )

    def delete(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete an automation. Experimental: may change without compatibility guarantees.
        Set automations to false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/experimental/automation/{automation_id}", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Read one automation. Experimental: may change without compatibility guarantees.
        Set automations to false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._get(
            path_template("/api/experimental/automation/{automation_id}", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    def pause(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Stop an automation from running until it is resumed. Experimental: may change
        without compatibility guarantees. Set automations to false in the directory's
        config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._post(
            path_template("/api/experimental/automation/{automation_id}/pause", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    def resume(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Resume a paused automation. A missed `at` runs once; repeating timers resume at
        their next slot. Event watches request replay from their saved cursor.
        Experimental: may change without compatibility guarantees. Set automations to
        false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._post(
            path_template("/api/experimental/automation/{automation_id}/resume", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    def run(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Run an active timer automation once now. Its schedule stays as it was, so it
        still runs at its next slot. Event automations run only when their event
        arrives. Experimental: may change without compatibility guarantees. Set
        automations to false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._post(
            path_template("/api/experimental/automation/{automation_id}/run", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )


class AsyncAutomationResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAutomationResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncAutomationResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAutomationResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncAutomationResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        action: AutomationActionInput,
        name: str,
        trigger: AutomationTrigger,
        directory: str | Omit = omit,
        expires: str | Omit = omit,
        session_id: SessionID | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Create an automation that sends a prompt, runs a Code Mode program, or runs a
        shell command at a time, every interval, or on a cron. Creating an MCP event
        watch requires the automation_create tool in a local session; a session ID over
        HTTP is not a watch authorization. Experimental: may change without
        compatibility guarantees. Set automations to false in the directory's config to
        disable access.

        Args:
          action: What it does: { type: "prompt", prompt, to? } sends a prompt; { type: "code",
              code, args? } runs Code Mode; { type: "shell", command } runs a fixed shell
              command.

          name: A short label shown in lists.

          trigger: When it runs: { type: "at", at: "in 20 minutes" | "2026-10-27T09:00" }, { type:
              "every", every: "1 hour" } or { type: "cron", cron: "0 9 * * 1-5" }, each with
              an optional tz. Or { type: "event", server, event, args? } for a connected MCP
              server advertising push delivery.

          directory: Where it runs when there is no Session. Defaults to the server user's home
              folder.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/automation",
            body=await async_maybe_transform(
                {
                    "action": action,
                    "name": name,
                    "trigger": trigger,
                    "directory": directory,
                    "expires": expires,
                    "session_id": session_id,
                },
                automation_create_params.AutomationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    async def list(
        self,
        *,
        directory: Optional[str] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationListResponse:
        """
        List automations, oldest first. Experimental: may change without compatibility
        guarantees. Set automations to false in the directory's config to disable
        access.

        Args:
          directory: Only automations in the project that owns this directory.

          session_id: Only automations created by this Session.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/experimental/automation",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "directory": directory,
                        "session_id": session_id,
                    },
                    automation_list_params.AutomationListParams,
                ),
                post_parser=DataWrapper[AutomationListResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationListResponse], DataWrapper[AutomationListResponse]),
        )

    async def delete(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete an automation. Experimental: may change without compatibility guarantees.
        Set automations to false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/experimental/automation/{automation_id}", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Read one automation. Experimental: may change without compatibility guarantees.
        Set automations to false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._get(
            path_template("/api/experimental/automation/{automation_id}", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    async def pause(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Stop an automation from running until it is resumed. Experimental: may change
        without compatibility guarantees. Set automations to false in the directory's
        config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._post(
            path_template("/api/experimental/automation/{automation_id}/pause", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    async def resume(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Resume a paused automation. A missed `at` runs once; repeating timers resume at
        their next slot. Event watches request replay from their saved cursor.
        Experimental: may change without compatibility guarantees. Set automations to
        false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._post(
            path_template("/api/experimental/automation/{automation_id}/resume", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )

    async def run(
        self,
        automation_id: AutomationID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationInfo:
        """
        Run an active timer automation once now. Its schedule stays as it was, so it
        still runs at its next slot. Event automations run only when their event
        arrives. Experimental: may change without compatibility guarantees. Set
        automations to false in the directory's config to disable access.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._post(
            path_template("/api/experimental/automation/{automation_id}/run", automation_id=automation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AutomationInfo]._unwrapper,
            ),
            cast_to=cast(Type[AutomationInfo], DataWrapper[AutomationInfo]),
        )


class AutomationResourceWithRawResponse:
    def __init__(self, automation: AutomationResource) -> None:
        self._automation = automation

        self.create = to_raw_response_wrapper(
            automation.create,
        )
        self.list = to_raw_response_wrapper(
            automation.list,
        )
        self.delete = to_raw_response_wrapper(
            automation.delete,
        )
        self.get = to_raw_response_wrapper(
            automation.get,
        )
        self.pause = to_raw_response_wrapper(
            automation.pause,
        )
        self.resume = to_raw_response_wrapper(
            automation.resume,
        )
        self.run = to_raw_response_wrapper(
            automation.run,
        )


class AsyncAutomationResourceWithRawResponse:
    def __init__(self, automation: AsyncAutomationResource) -> None:
        self._automation = automation

        self.create = async_to_raw_response_wrapper(
            automation.create,
        )
        self.list = async_to_raw_response_wrapper(
            automation.list,
        )
        self.delete = async_to_raw_response_wrapper(
            automation.delete,
        )
        self.get = async_to_raw_response_wrapper(
            automation.get,
        )
        self.pause = async_to_raw_response_wrapper(
            automation.pause,
        )
        self.resume = async_to_raw_response_wrapper(
            automation.resume,
        )
        self.run = async_to_raw_response_wrapper(
            automation.run,
        )


class AutomationResourceWithStreamingResponse:
    def __init__(self, automation: AutomationResource) -> None:
        self._automation = automation

        self.create = to_streamed_response_wrapper(
            automation.create,
        )
        self.list = to_streamed_response_wrapper(
            automation.list,
        )
        self.delete = to_streamed_response_wrapper(
            automation.delete,
        )
        self.get = to_streamed_response_wrapper(
            automation.get,
        )
        self.pause = to_streamed_response_wrapper(
            automation.pause,
        )
        self.resume = to_streamed_response_wrapper(
            automation.resume,
        )
        self.run = to_streamed_response_wrapper(
            automation.run,
        )


class AsyncAutomationResourceWithStreamingResponse:
    def __init__(self, automation: AsyncAutomationResource) -> None:
        self._automation = automation

        self.create = async_to_streamed_response_wrapper(
            automation.create,
        )
        self.list = async_to_streamed_response_wrapper(
            automation.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            automation.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            automation.get,
        )
        self.pause = async_to_streamed_response_wrapper(
            automation.pause,
        )
        self.resume = async_to_streamed_response_wrapper(
            automation.resume,
        )
        self.run = async_to_streamed_response_wrapper(
            automation.run,
        )
