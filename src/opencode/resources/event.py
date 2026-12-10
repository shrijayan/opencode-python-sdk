# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Union, Optional, cast
from typing_extensions import Literal

import httpx

from ..types import event_subscribe_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._streaming import Stream, AsyncStream
from .._base_client import make_request_options
from ..types.shared.event import Event

__all__ = ["EventResource", "AsyncEventResource"]


class EventResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> EventResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return EventResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EventResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return EventResourceWithStreamingResponse(self)

    def subscribe(
        self,
        *,
        types: Optional[
            SequenceNotStr[
                Union[
                    Literal[
                        "location.shutdown",
                        "models-dev.refreshed",
                        "credential.updated",
                        "credential.switched",
                        "integration.updated",
                        "provider.updated",
                        "model.updated",
                        "agent.updated",
                        "session.created",
                        "session.agent.selected",
                        "session.model.selected",
                        "session.moved",
                        "session.renamed",
                        "session.metadata.updated",
                        "session.permissions",
                        "session.viewed",
                        "session.archived",
                        "session.unarchived",
                        "session.usage.updated",
                        "session.deleted",
                        "session.forked",
                        "session.inbox.delivered",
                        "session.inbox.enqueued",
                        "session.inbox.cancelled",
                        "session.inbox.delivery.changed",
                        "session.execution.started",
                        "session.execution.succeeded",
                        "session.execution.failed",
                        "session.execution.interrupted",
                        "session.instructions.updated",
                        "session.synthetic",
                        "session.skill.activated",
                        "session.shell.started",
                        "session.shell.ended",
                        "session.step.started",
                        "session.step.first-token",
                        "session.step.streamed",
                        "session.step.ended",
                        "session.step.failed",
                        "session.text.started",
                        "session.text.delta",
                        "session.text.ended",
                        "session.reasoning.started",
                        "session.reasoning.delta",
                        "session.reasoning.ended",
                        "session.tool.input.started",
                        "session.tool.input.delta",
                        "session.tool.input.ended",
                        "session.tool.called",
                        "session.tool.durable",
                        "session.tool.progress",
                        "session.tool.success",
                        "session.tool.failed",
                        "session.retry.scheduled",
                        "session.compaction.started",
                        "session.compaction.delta",
                        "session.compaction.ended",
                        "session.compaction.failed",
                        "session.revert.staged",
                        "session.revert.cleared",
                        "session.revert.committed",
                        "filesystem.changed",
                        "reference.updated",
                        "permission.asked",
                        "permission.replied",
                        "plugin.updated",
                        "project.updated",
                        "worktree.updated",
                        "worktree.resolved",
                        "command.updated",
                        "config.updated",
                        "skill.updated",
                        "pty.created",
                        "pty.updated",
                        "pty.exited",
                        "pty.deleted",
                        "persistent-pty.added",
                        "persistent-pty.removed",
                        "persistent-pty.updated",
                        "shell.created",
                        "shell.exited",
                        "shell.deleted",
                        "experimental.job.updated",
                        "form.created",
                        "form.replied",
                        "form.cancelled",
                        "websearch.updated",
                        "experimental.push.updated",
                        "artifact.updated",
                        "env_secret.updated",
                        "session.status",
                        "session.idle",
                        "tui.prompt.append",
                        "tui.command.execute",
                        "tui.toast.show",
                        "tui.session.select",
                        "installation.updated",
                        "installation.update-available",
                        "vcs.branch.updated",
                        "mcp.status.changed",
                        "mcp.resources.changed",
                        "experimental.mcp.event",
                    ],
                    str,
                ]
            ]
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream[Event]:
        """
        Subscribe to native events and plugin RPC events across all server locations.
        Volatile by contract: a slow consumer overflows and fails the stream, and events
        during disconnection are missed.

        Args:
          types: Only send events of these types, plus the initial server.connected event. When
              omitted, all events are sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/event",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"types": types}, event_subscribe_params.EventSubscribeParams),
            ),
            cast_to=cast(Any, Event),  # Union types cannot be passed in as arguments in the type system
            stream=True,
            stream_cls=Stream[Event],
        )


class AsyncEventResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncEventResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncEventResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEventResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncEventResourceWithStreamingResponse(self)

    async def subscribe(
        self,
        *,
        types: Optional[
            SequenceNotStr[
                Union[
                    Literal[
                        "location.shutdown",
                        "models-dev.refreshed",
                        "credential.updated",
                        "credential.switched",
                        "integration.updated",
                        "provider.updated",
                        "model.updated",
                        "agent.updated",
                        "session.created",
                        "session.agent.selected",
                        "session.model.selected",
                        "session.moved",
                        "session.renamed",
                        "session.metadata.updated",
                        "session.permissions",
                        "session.viewed",
                        "session.archived",
                        "session.unarchived",
                        "session.usage.updated",
                        "session.deleted",
                        "session.forked",
                        "session.inbox.delivered",
                        "session.inbox.enqueued",
                        "session.inbox.cancelled",
                        "session.inbox.delivery.changed",
                        "session.execution.started",
                        "session.execution.succeeded",
                        "session.execution.failed",
                        "session.execution.interrupted",
                        "session.instructions.updated",
                        "session.synthetic",
                        "session.skill.activated",
                        "session.shell.started",
                        "session.shell.ended",
                        "session.step.started",
                        "session.step.first-token",
                        "session.step.streamed",
                        "session.step.ended",
                        "session.step.failed",
                        "session.text.started",
                        "session.text.delta",
                        "session.text.ended",
                        "session.reasoning.started",
                        "session.reasoning.delta",
                        "session.reasoning.ended",
                        "session.tool.input.started",
                        "session.tool.input.delta",
                        "session.tool.input.ended",
                        "session.tool.called",
                        "session.tool.durable",
                        "session.tool.progress",
                        "session.tool.success",
                        "session.tool.failed",
                        "session.retry.scheduled",
                        "session.compaction.started",
                        "session.compaction.delta",
                        "session.compaction.ended",
                        "session.compaction.failed",
                        "session.revert.staged",
                        "session.revert.cleared",
                        "session.revert.committed",
                        "filesystem.changed",
                        "reference.updated",
                        "permission.asked",
                        "permission.replied",
                        "plugin.updated",
                        "project.updated",
                        "worktree.updated",
                        "worktree.resolved",
                        "command.updated",
                        "config.updated",
                        "skill.updated",
                        "pty.created",
                        "pty.updated",
                        "pty.exited",
                        "pty.deleted",
                        "persistent-pty.added",
                        "persistent-pty.removed",
                        "persistent-pty.updated",
                        "shell.created",
                        "shell.exited",
                        "shell.deleted",
                        "experimental.job.updated",
                        "form.created",
                        "form.replied",
                        "form.cancelled",
                        "websearch.updated",
                        "experimental.push.updated",
                        "artifact.updated",
                        "env_secret.updated",
                        "session.status",
                        "session.idle",
                        "tui.prompt.append",
                        "tui.command.execute",
                        "tui.toast.show",
                        "tui.session.select",
                        "installation.updated",
                        "installation.update-available",
                        "vcs.branch.updated",
                        "mcp.status.changed",
                        "mcp.resources.changed",
                        "experimental.mcp.event",
                    ],
                    str,
                ]
            ]
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncStream[Event]:
        """
        Subscribe to native events and plugin RPC events across all server locations.
        Volatile by contract: a slow consumer overflows and fails the stream, and events
        during disconnection are missed.

        Args:
          types: Only send events of these types, plus the initial server.connected event. When
              omitted, all events are sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/event",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"types": types}, event_subscribe_params.EventSubscribeParams),
            ),
            cast_to=cast(Any, Event),  # Union types cannot be passed in as arguments in the type system
            stream=True,
            stream_cls=AsyncStream[Event],
        )


class EventResourceWithRawResponse:
    def __init__(self, event: EventResource) -> None:
        self._event = event

        self.subscribe = to_raw_response_wrapper(
            event.subscribe,
        )


class AsyncEventResourceWithRawResponse:
    def __init__(self, event: AsyncEventResource) -> None:
        self._event = event

        self.subscribe = async_to_raw_response_wrapper(
            event.subscribe,
        )


class EventResourceWithStreamingResponse:
    def __init__(self, event: EventResource) -> None:
        self._event = event

        self.subscribe = to_streamed_response_wrapper(
            event.subscribe,
        )


class AsyncEventResourceWithStreamingResponse:
    def __init__(self, event: AsyncEventResource) -> None:
        self._event = event

        self.subscribe = async_to_streamed_response_wrapper(
            event.subscribe,
        )
