# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Iterable, Optional, cast

import httpx

from .video import (
    VideoResource,
    AsyncVideoResource,
    VideoResourceWithRawResponse,
    AsyncVideoResourceWithRawResponse,
    VideoResourceWithStreamingResponse,
    AsyncVideoResourceWithStreamingResponse,
)
from ...types import generate_text_params, generate_image_params, generate_decisions_params
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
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
from ...types.generate_text_response import GenerateTextResponse
from ...types.shared_params.model_ref import ModelRef
from ...types.shared_params.generate_file import GenerateFile
from ...types.shared.generate_image_result import GenerateImageResult
from ...types.shared.generate_decision_result import GenerateDecisionResult
from ...types.shared_params.generate_image_aspect import GenerateImageAspect
from ...types.shared_params.generate_decision_part import GenerateDecisionPart
from ...types.shared_params.generate_image_resolution import GenerateImageResolution
from ...types.shared_params.generate_decision_question import GenerateDecisionQuestion

__all__ = ["GenerateResource", "AsyncGenerateResource"]


class GenerateResource(SyncAPIResource):
    @cached_property
    def video(self) -> VideoResource:
        return VideoResource(self._client)

    @cached_property
    def with_raw_response(self) -> GenerateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return GenerateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GenerateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return GenerateResourceWithStreamingResponse(self)

    def decisions(
        self,
        *,
        input: Iterable[GenerateDecisionPart],
        model: ModelRef,
        questions: Iterable[GenerateDecisionQuestion],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateDecisionResult:
        """
        Ask a decision model typed predicate, choice and score questions about the input
        and return one probability-bearing answer per question, in question order.
        Stateless: nothing is stored.

        Args:
          input: The evidence every question is asked about, in order

          questions: Question names must be unique; duplicates fail with InvalidRequestError

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/generate/decisions",
            body=maybe_transform(
                {
                    "input": input,
                    "model": model,
                    "questions": questions,
                },
                generate_decisions_params.GenerateDecisionsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateDecisionResult]._unwrapper,
            ),
            cast_to=cast(Type[GenerateDecisionResult], DataWrapper[GenerateDecisionResult]),
        )

    def image(
        self,
        *,
        model: ModelRef,
        prompt: str,
        aspect: GenerateImageAspect | Omit = omit,
        images: Iterable[GenerateFile] | Omit = omit,
        n: int | Omit = omit,
        resolution: GenerateImageResolution | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateImageResult:
        """
        Generate or edit images with an image model using the server's base
        configuration and return them as base64. Stateless: nothing is stored.

        Args:
          aspect: Aspect ratio as width:height, for example 16:9

          resolution: Size tier such as 1K, 2K or 4K; 1K is about as many pixels as 1024x1024 at the
              requested aspect

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/generate/image",
            body=maybe_transform(
                {
                    "model": model,
                    "prompt": prompt,
                    "aspect": aspect,
                    "images": images,
                    "n": n,
                    "resolution": resolution,
                },
                generate_image_params.GenerateImageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateImageResult]._unwrapper,
            ),
            cast_to=cast(Type[GenerateImageResult], DataWrapper[GenerateImageResult]),
        )

    def text(
        self,
        *,
        prompt: str,
        model: Optional[ModelRef] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateTextResponse:
        """
        Run one stateless model generation using the server's base configuration and
        return the assistant text. Uses the base configuration's default model when none
        is specified.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/generate/text",
            body=maybe_transform(
                {
                    "prompt": prompt,
                    "model": model,
                },
                generate_text_params.GenerateTextParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateTextResponse]._unwrapper,
            ),
            cast_to=cast(Type[GenerateTextResponse], DataWrapper[GenerateTextResponse]),
        )


class AsyncGenerateResource(AsyncAPIResource):
    @cached_property
    def video(self) -> AsyncVideoResource:
        return AsyncVideoResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncGenerateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncGenerateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGenerateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncGenerateResourceWithStreamingResponse(self)

    async def decisions(
        self,
        *,
        input: Iterable[GenerateDecisionPart],
        model: ModelRef,
        questions: Iterable[GenerateDecisionQuestion],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateDecisionResult:
        """
        Ask a decision model typed predicate, choice and score questions about the input
        and return one probability-bearing answer per question, in question order.
        Stateless: nothing is stored.

        Args:
          input: The evidence every question is asked about, in order

          questions: Question names must be unique; duplicates fail with InvalidRequestError

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/generate/decisions",
            body=await async_maybe_transform(
                {
                    "input": input,
                    "model": model,
                    "questions": questions,
                },
                generate_decisions_params.GenerateDecisionsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateDecisionResult]._unwrapper,
            ),
            cast_to=cast(Type[GenerateDecisionResult], DataWrapper[GenerateDecisionResult]),
        )

    async def image(
        self,
        *,
        model: ModelRef,
        prompt: str,
        aspect: GenerateImageAspect | Omit = omit,
        images: Iterable[GenerateFile] | Omit = omit,
        n: int | Omit = omit,
        resolution: GenerateImageResolution | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateImageResult:
        """
        Generate or edit images with an image model using the server's base
        configuration and return them as base64. Stateless: nothing is stored.

        Args:
          aspect: Aspect ratio as width:height, for example 16:9

          resolution: Size tier such as 1K, 2K or 4K; 1K is about as many pixels as 1024x1024 at the
              requested aspect

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/generate/image",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "prompt": prompt,
                    "aspect": aspect,
                    "images": images,
                    "n": n,
                    "resolution": resolution,
                },
                generate_image_params.GenerateImageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateImageResult]._unwrapper,
            ),
            cast_to=cast(Type[GenerateImageResult], DataWrapper[GenerateImageResult]),
        )

    async def text(
        self,
        *,
        prompt: str,
        model: Optional[ModelRef] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateTextResponse:
        """
        Run one stateless model generation using the server's base configuration and
        return the assistant text. Uses the base configuration's default model when none
        is specified.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/generate/text",
            body=await async_maybe_transform(
                {
                    "prompt": prompt,
                    "model": model,
                },
                generate_text_params.GenerateTextParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateTextResponse]._unwrapper,
            ),
            cast_to=cast(Type[GenerateTextResponse], DataWrapper[GenerateTextResponse]),
        )


class GenerateResourceWithRawResponse:
    def __init__(self, generate: GenerateResource) -> None:
        self._generate = generate

        self.decisions = to_raw_response_wrapper(
            generate.decisions,
        )
        self.image = to_raw_response_wrapper(
            generate.image,
        )
        self.text = to_raw_response_wrapper(
            generate.text,
        )

    @cached_property
    def video(self) -> VideoResourceWithRawResponse:
        return VideoResourceWithRawResponse(self._generate.video)


class AsyncGenerateResourceWithRawResponse:
    def __init__(self, generate: AsyncGenerateResource) -> None:
        self._generate = generate

        self.decisions = async_to_raw_response_wrapper(
            generate.decisions,
        )
        self.image = async_to_raw_response_wrapper(
            generate.image,
        )
        self.text = async_to_raw_response_wrapper(
            generate.text,
        )

    @cached_property
    def video(self) -> AsyncVideoResourceWithRawResponse:
        return AsyncVideoResourceWithRawResponse(self._generate.video)


class GenerateResourceWithStreamingResponse:
    def __init__(self, generate: GenerateResource) -> None:
        self._generate = generate

        self.decisions = to_streamed_response_wrapper(
            generate.decisions,
        )
        self.image = to_streamed_response_wrapper(
            generate.image,
        )
        self.text = to_streamed_response_wrapper(
            generate.text,
        )

    @cached_property
    def video(self) -> VideoResourceWithStreamingResponse:
        return VideoResourceWithStreamingResponse(self._generate.video)


class AsyncGenerateResourceWithStreamingResponse:
    def __init__(self, generate: AsyncGenerateResource) -> None:
        self._generate = generate

        self.decisions = async_to_streamed_response_wrapper(
            generate.decisions,
        )
        self.image = async_to_streamed_response_wrapper(
            generate.image,
        )
        self.text = async_to_streamed_response_wrapper(
            generate.text,
        )

    @cached_property
    def video(self) -> AsyncVideoResourceWithStreamingResponse:
        return AsyncVideoResourceWithStreamingResponse(self._generate.video)
