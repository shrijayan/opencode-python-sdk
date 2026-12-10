# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import skill_file_params, skill_list_params
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.skill_list_response import SkillListResponse
from ..types.shared_params.skill_id import SkillID

__all__ = ["SkillResource", "AsyncSkillResource"]


class SkillResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SkillResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return SkillResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SkillResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return SkillResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        location: Optional[skill_list_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SkillListResponse:
        """
        Retrieve currently registered skills.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/skill",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, skill_list_params.SkillListParams),
            ),
            cast_to=SkillListResponse,
        )

    def file(
        self,
        path: str,
        *,
        skill_id: SkillID,
        location: Optional[skill_file_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Read one file of a skill, loading it when the skill serves it on demand.
        SKILL.md returns the body without frontmatter. Experimental: may change without
        compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not skill_id:
            raise ValueError(f"Expected a non-empty value for `skill_id` but received {skill_id!r}")
        if not path:
            raise ValueError(f"Expected a non-empty value for `path` but received {path!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/api/experimental/skill/{skill_id}/file/{path}", skill_id=skill_id, path=path),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, skill_file_params.SkillFileParams),
            ),
            cast_to=NoneType,
        )


class AsyncSkillResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSkillResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncSkillResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSkillResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncSkillResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        location: Optional[skill_list_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SkillListResponse:
        """
        Retrieve currently registered skills.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/skill",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, skill_list_params.SkillListParams),
            ),
            cast_to=SkillListResponse,
        )

    async def file(
        self,
        path: str,
        *,
        skill_id: SkillID,
        location: Optional[skill_file_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Read one file of a skill, loading it when the skill serves it on demand.
        SKILL.md returns the body without frontmatter. Experimental: may change without
        compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not skill_id:
            raise ValueError(f"Expected a non-empty value for `skill_id` but received {skill_id!r}")
        if not path:
            raise ValueError(f"Expected a non-empty value for `path` but received {path!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/api/experimental/skill/{skill_id}/file/{path}", skill_id=skill_id, path=path),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, skill_file_params.SkillFileParams),
            ),
            cast_to=NoneType,
        )


class SkillResourceWithRawResponse:
    def __init__(self, skill: SkillResource) -> None:
        self._skill = skill

        self.list = to_raw_response_wrapper(
            skill.list,
        )
        self.file = to_raw_response_wrapper(
            skill.file,
        )


class AsyncSkillResourceWithRawResponse:
    def __init__(self, skill: AsyncSkillResource) -> None:
        self._skill = skill

        self.list = async_to_raw_response_wrapper(
            skill.list,
        )
        self.file = async_to_raw_response_wrapper(
            skill.file,
        )


class SkillResourceWithStreamingResponse:
    def __init__(self, skill: SkillResource) -> None:
        self._skill = skill

        self.list = to_streamed_response_wrapper(
            skill.list,
        )
        self.file = to_streamed_response_wrapper(
            skill.file,
        )


class AsyncSkillResourceWithStreamingResponse:
    def __init__(self, skill: AsyncSkillResource) -> None:
        self._skill = skill

        self.list = async_to_streamed_response_wrapper(
            skill.list,
        )
        self.file = async_to_streamed_response_wrapper(
            skill.file,
        )
