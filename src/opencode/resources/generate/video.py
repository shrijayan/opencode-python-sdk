# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Iterable, cast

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
from ..._wrappers import DataWrapper
from ..._base_client import make_request_options
from ...types.generate import video_create_params
from ...types.shared_params.model_ref import ModelRef
from ...types.shared.generate_video_job import GenerateVideoJob
from ...types.shared_params.generate_file import GenerateFile
from ...types.shared.generate_video_running import GenerateVideoRunning
from ...types.shared_params.generate_video_id import GenerateVideoID
from ...types.shared_params.generate_image_file import GenerateImageFile
from ...types.shared_params.generate_video_aspect import GenerateVideoAspect
from ...types.shared_params.generate_video_resolution import GenerateVideoResolution

__all__ = ["VideoResource", "AsyncVideoResource"]


class VideoResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> VideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return VideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return VideoResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        model: ModelRef,
        prompt: str,
        aspect: GenerateVideoAspect | Omit = omit,
        duration: int | Omit = omit,
        end: GenerateImageFile | Omit = omit,
        references: Iterable[GenerateFile] | Omit = omit,
        resolution: GenerateVideoResolution | Omit = omit,
        sound: bool | Omit = omit,
        start: GenerateImageFile | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateVideoRunning:
        """
        Submit a video job to a video model using the server's base configuration and
        return its ID once the provider accepted it. The server polls the job and stores
        the finished videos as blobs; read the job with GET
        /api/experimental/generate/video/:id and the video with GET
        /api/experimental/blob/:blobID/content. Experimental: may change without
        compatibility guarantees.

        Args:
          aspect: Aspect ratio as width:height, or auto to follow the start image

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/generate/video",
            body=maybe_transform(
                {
                    "model": model,
                    "prompt": prompt,
                    "aspect": aspect,
                    "duration": duration,
                    "end": end,
                    "references": references,
                    "resolution": resolution,
                    "sound": sound,
                    "start": start,
                },
                video_create_params.VideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateVideoRunning]._unwrapper,
            ),
            cast_to=cast(Type[GenerateVideoRunning], DataWrapper[GenerateVideoRunning]),
        )

    def get(
        self,
        id: GenerateVideoID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateVideoJob:
        """
        Read a video job: running, completed with its videos' blobs, or error with a
        reason. Jobs survive a server restart, which resumes polling running ones. A job
        is not found 24 hours after it finished, or once none of its blobs remain.
        Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/api/experimental/generate/video/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateVideoJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateVideoJob], DataWrapper[GenerateVideoJob]),
        )


class AsyncVideoResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncVideoResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        model: ModelRef,
        prompt: str,
        aspect: GenerateVideoAspect | Omit = omit,
        duration: int | Omit = omit,
        end: GenerateImageFile | Omit = omit,
        references: Iterable[GenerateFile] | Omit = omit,
        resolution: GenerateVideoResolution | Omit = omit,
        sound: bool | Omit = omit,
        start: GenerateImageFile | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateVideoRunning:
        """
        Submit a video job to a video model using the server's base configuration and
        return its ID once the provider accepted it. The server polls the job and stores
        the finished videos as blobs; read the job with GET
        /api/experimental/generate/video/:id and the video with GET
        /api/experimental/blob/:blobID/content. Experimental: may change without
        compatibility guarantees.

        Args:
          aspect: Aspect ratio as width:height, or auto to follow the start image

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/generate/video",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "prompt": prompt,
                    "aspect": aspect,
                    "duration": duration,
                    "end": end,
                    "references": references,
                    "resolution": resolution,
                    "sound": sound,
                    "start": start,
                },
                video_create_params.VideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateVideoRunning]._unwrapper,
            ),
            cast_to=cast(Type[GenerateVideoRunning], DataWrapper[GenerateVideoRunning]),
        )

    async def get(
        self,
        id: GenerateVideoID,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateVideoJob:
        """
        Read a video job: running, completed with its videos' blobs, or error with a
        reason. Jobs survive a server restart, which resumes polling running ones. A job
        is not found 24 hours after it finished, or once none of its blobs remain.
        Experimental: may change without compatibility guarantees.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/api/experimental/generate/video/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateVideoJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateVideoJob], DataWrapper[GenerateVideoJob]),
        )


class VideoResourceWithRawResponse:
    def __init__(self, video: VideoResource) -> None:
        self._video = video

        self.create = to_raw_response_wrapper(
            video.create,
        )
        self.get = to_raw_response_wrapper(
            video.get,
        )


class AsyncVideoResourceWithRawResponse:
    def __init__(self, video: AsyncVideoResource) -> None:
        self._video = video

        self.create = async_to_raw_response_wrapper(
            video.create,
        )
        self.get = async_to_raw_response_wrapper(
            video.get,
        )


class VideoResourceWithStreamingResponse:
    def __init__(self, video: VideoResource) -> None:
        self._video = video

        self.create = to_streamed_response_wrapper(
            video.create,
        )
        self.get = to_streamed_response_wrapper(
            video.get,
        )


class AsyncVideoResourceWithStreamingResponse:
    def __init__(self, video: AsyncVideoResource) -> None:
        self._video = video

        self.create = async_to_streamed_response_wrapper(
            video.create,
        )
        self.get = async_to_streamed_response_wrapper(
            video.get,
        )
