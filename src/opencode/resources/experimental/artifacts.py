# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional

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
from ..._base_client import make_request_options
from ...types.experimental import (
    artifact_get_params,
    artifact_list_params,
    artifact_view_params,
    artifact_create_params,
    artifact_delete_params,
    artifact_update_params,
    artifact_providers_params,
)
from ...types.shared_params.session_id import SessionID
from ...types.shared_params.artifact_id import ArtifactID
from ...types.shared_params.artifact_visibility import ArtifactVisibility
from ...types.experimental.artifact_get_response import ArtifactGetResponse
from ...types.shared_params.artifact_provider_id import ArtifactProviderID
from ...types.experimental.artifact_list_response import ArtifactListResponse
from ...types.experimental.artifact_create_response import ArtifactCreateResponse
from ...types.experimental.artifact_update_response import ArtifactUpdateResponse
from ...types.experimental.artifact_providers_response import ArtifactProvidersResponse

__all__ = ["ArtifactsResource", "AsyncArtifactsResource"]


class ArtifactsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ArtifactsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return ArtifactsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ArtifactsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return ArtifactsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        files: Dict[str, str],
        title: str,
        entry: str | Omit = omit,
        location: Optional[artifact_create_params.Location] | Omit = omit,
        provider: str | Omit = omit,
        session_id: SessionID | Omit = omit,
        visibility: ArtifactVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactCreateResponse:
        """
        Publish a new artifact through the selected or default artifact provider.
        Experimental: needs experimental.artifacts in the Location's config and may
        change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/experimental/artifacts",
            body=maybe_transform(
                {
                    "files": files,
                    "title": title,
                    "entry": entry,
                    "provider": provider,
                    "session_id": session_id,
                    "visibility": visibility,
                },
                artifact_create_params.ArtifactCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, artifact_create_params.ArtifactCreateParams),
            ),
            cast_to=ArtifactCreateResponse,
        )

    def update(
        self,
        artifact_id: ArtifactID,
        *,
        files: Dict[str, str],
        entry: str | Omit = omit,
        location: Optional[artifact_update_params.Location] | Omit = omit,
        session_id: SessionID | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactUpdateResponse:
        """
        Replace an artifact's files at the same ID and URL. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        return self._patch(
            path_template("/api/experimental/artifacts/{artifact_id}", artifact_id=artifact_id),
            body=maybe_transform(
                {
                    "files": files,
                    "entry": entry,
                    "session_id": session_id,
                    "title": title,
                },
                artifact_update_params.ArtifactUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, artifact_update_params.ArtifactUpdateParams),
            ),
            cast_to=ArtifactUpdateResponse,
        )

    def list(
        self,
        *,
        location: Optional[artifact_list_params.Location] | Omit = omit,
        provider: Optional[ArtifactProviderID] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactListResponse:
        """
        List published artifacts, newest update first. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/experimental/artifacts",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "location": location,
                        "provider": provider,
                        "session_id": session_id,
                    },
                    artifact_list_params.ArtifactListParams,
                ),
            ),
            cast_to=ArtifactListResponse,
        )

    def delete(
        self,
        artifact_id: ArtifactID,
        *,
        location: Optional[artifact_delete_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove an artifact and its stored files. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/experimental/artifacts/{artifact_id}", artifact_id=artifact_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, artifact_delete_params.ArtifactDeleteParams),
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        artifact_id: ArtifactID,
        *,
        location: Optional[artifact_get_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactGetResponse:
        """
        Read an artifact's metadata and file contents. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        return self._get(
            path_template("/api/experimental/artifacts/{artifact_id}", artifact_id=artifact_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, artifact_get_params.ArtifactGetParams),
            ),
            cast_to=ArtifactGetResponse,
        )

    def providers(
        self,
        *,
        location: Optional[artifact_providers_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactProvidersResponse:
        """
        Return active artifact providers and default. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/experimental/artifacts/providers",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, artifact_providers_params.ArtifactProvidersParams),
            ),
            cast_to=ArtifactProvidersResponse,
        )

    def view(
        self,
        path: str,
        *,
        artifact_id: ArtifactID,
        location: Optional[artifact_view_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Serve HTML and static files from the local provider. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        if not path:
            raise ValueError(f"Expected a non-empty value for `path` but received {path!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/api/experimental/artifacts/{artifact_id}/view/{path}", artifact_id=artifact_id, path=path),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"location": location}, artifact_view_params.ArtifactViewParams),
            ),
            cast_to=NoneType,
        )


class AsyncArtifactsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncArtifactsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncArtifactsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncArtifactsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncArtifactsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        files: Dict[str, str],
        title: str,
        entry: str | Omit = omit,
        location: Optional[artifact_create_params.Location] | Omit = omit,
        provider: str | Omit = omit,
        session_id: SessionID | Omit = omit,
        visibility: ArtifactVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactCreateResponse:
        """
        Publish a new artifact through the selected or default artifact provider.
        Experimental: needs experimental.artifacts in the Location's config and may
        change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/experimental/artifacts",
            body=await async_maybe_transform(
                {
                    "files": files,
                    "title": title,
                    "entry": entry,
                    "provider": provider,
                    "session_id": session_id,
                    "visibility": visibility,
                },
                artifact_create_params.ArtifactCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, artifact_create_params.ArtifactCreateParams),
            ),
            cast_to=ArtifactCreateResponse,
        )

    async def update(
        self,
        artifact_id: ArtifactID,
        *,
        files: Dict[str, str],
        entry: str | Omit = omit,
        location: Optional[artifact_update_params.Location] | Omit = omit,
        session_id: SessionID | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactUpdateResponse:
        """
        Replace an artifact's files at the same ID and URL. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        return await self._patch(
            path_template("/api/experimental/artifacts/{artifact_id}", artifact_id=artifact_id),
            body=await async_maybe_transform(
                {
                    "files": files,
                    "entry": entry,
                    "session_id": session_id,
                    "title": title,
                },
                artifact_update_params.ArtifactUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, artifact_update_params.ArtifactUpdateParams),
            ),
            cast_to=ArtifactUpdateResponse,
        )

    async def list(
        self,
        *,
        location: Optional[artifact_list_params.Location] | Omit = omit,
        provider: Optional[ArtifactProviderID] | Omit = omit,
        session_id: Optional[SessionID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactListResponse:
        """
        List published artifacts, newest update first. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/experimental/artifacts",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "location": location,
                        "provider": provider,
                        "session_id": session_id,
                    },
                    artifact_list_params.ArtifactListParams,
                ),
            ),
            cast_to=ArtifactListResponse,
        )

    async def delete(
        self,
        artifact_id: ArtifactID,
        *,
        location: Optional[artifact_delete_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove an artifact and its stored files. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/experimental/artifacts/{artifact_id}", artifact_id=artifact_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, artifact_delete_params.ArtifactDeleteParams),
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        artifact_id: ArtifactID,
        *,
        location: Optional[artifact_get_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactGetResponse:
        """
        Read an artifact's metadata and file contents. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        return await self._get(
            path_template("/api/experimental/artifacts/{artifact_id}", artifact_id=artifact_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, artifact_get_params.ArtifactGetParams),
            ),
            cast_to=ArtifactGetResponse,
        )

    async def providers(
        self,
        *,
        location: Optional[artifact_providers_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ArtifactProvidersResponse:
        """
        Return active artifact providers and default. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/experimental/artifacts/providers",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"location": location}, artifact_providers_params.ArtifactProvidersParams
                ),
            ),
            cast_to=ArtifactProvidersResponse,
        )

    async def view(
        self,
        path: str,
        *,
        artifact_id: ArtifactID,
        location: Optional[artifact_view_params.Location] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Serve HTML and static files from the local provider. Experimental: needs
        experimental.artifacts in the Location's config and may change without notice.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not artifact_id:
            raise ValueError(f"Expected a non-empty value for `artifact_id` but received {artifact_id!r}")
        if not path:
            raise ValueError(f"Expected a non-empty value for `path` but received {path!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/api/experimental/artifacts/{artifact_id}/view/{path}", artifact_id=artifact_id, path=path),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"location": location}, artifact_view_params.ArtifactViewParams),
            ),
            cast_to=NoneType,
        )


class ArtifactsResourceWithRawResponse:
    def __init__(self, artifacts: ArtifactsResource) -> None:
        self._artifacts = artifacts

        self.create = to_raw_response_wrapper(
            artifacts.create,
        )
        self.update = to_raw_response_wrapper(
            artifacts.update,
        )
        self.list = to_raw_response_wrapper(
            artifacts.list,
        )
        self.delete = to_raw_response_wrapper(
            artifacts.delete,
        )
        self.get = to_raw_response_wrapper(
            artifacts.get,
        )
        self.providers = to_raw_response_wrapper(
            artifacts.providers,
        )
        self.view = to_raw_response_wrapper(
            artifacts.view,
        )


class AsyncArtifactsResourceWithRawResponse:
    def __init__(self, artifacts: AsyncArtifactsResource) -> None:
        self._artifacts = artifacts

        self.create = async_to_raw_response_wrapper(
            artifacts.create,
        )
        self.update = async_to_raw_response_wrapper(
            artifacts.update,
        )
        self.list = async_to_raw_response_wrapper(
            artifacts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            artifacts.delete,
        )
        self.get = async_to_raw_response_wrapper(
            artifacts.get,
        )
        self.providers = async_to_raw_response_wrapper(
            artifacts.providers,
        )
        self.view = async_to_raw_response_wrapper(
            artifacts.view,
        )


class ArtifactsResourceWithStreamingResponse:
    def __init__(self, artifacts: ArtifactsResource) -> None:
        self._artifacts = artifacts

        self.create = to_streamed_response_wrapper(
            artifacts.create,
        )
        self.update = to_streamed_response_wrapper(
            artifacts.update,
        )
        self.list = to_streamed_response_wrapper(
            artifacts.list,
        )
        self.delete = to_streamed_response_wrapper(
            artifacts.delete,
        )
        self.get = to_streamed_response_wrapper(
            artifacts.get,
        )
        self.providers = to_streamed_response_wrapper(
            artifacts.providers,
        )
        self.view = to_streamed_response_wrapper(
            artifacts.view,
        )


class AsyncArtifactsResourceWithStreamingResponse:
    def __init__(self, artifacts: AsyncArtifactsResource) -> None:
        self._artifacts = artifacts

        self.create = async_to_streamed_response_wrapper(
            artifacts.create,
        )
        self.update = async_to_streamed_response_wrapper(
            artifacts.update,
        )
        self.list = async_to_streamed_response_wrapper(
            artifacts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            artifacts.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            artifacts.get,
        )
        self.providers = async_to_streamed_response_wrapper(
            artifacts.providers,
        )
        self.view = async_to_streamed_response_wrapper(
            artifacts.view,
        )
