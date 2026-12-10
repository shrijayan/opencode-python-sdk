# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ...types.experimental import secret_set_params, secret_list_params, secret_remove_params
from ...types.shared_params.project_id import ProjectID
from ...types.shared.env_secret_summary import EnvSecretSummary
from ...types.shared_params.env_secret_name import EnvSecretName
from ...types.shared_params.env_secret_scope import EnvSecretScope
from ...types.experimental.secret_list_response import SecretListResponse

__all__ = ["SecretResource", "AsyncSecretResource"]


class SecretResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SecretResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return SecretResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SecretResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return SecretResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        project_id: Optional[ProjectID] | Omit = omit,
        scope: Optional[EnvSecretScope] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SecretListResponse:
        """
        List stored environment secret metadata (names, scopes, timestamps). Secret
        values are never returned. Experimental: may change without compatibility
        guarantees.

        Args:
          project_id: Optional project ID to include project-scoped secrets alongside global secrets.

          scope: Optional scope filter: global or project.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/experimental/secret",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "project_id": project_id,
                        "scope": scope,
                    },
                    secret_list_params.SecretListParams,
                ),
                post_parser=DataWrapper[SecretListResponse]._unwrapper,
            ),
            cast_to=cast(Type[SecretListResponse], DataWrapper[SecretListResponse]),
        )

    def remove(
        self,
        *,
        name: EnvSecretName,
        scope: EnvSecretScope,
        project_id: Optional[ProjectID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a stored environment secret by name and scope. Experimental: may change
        without compatibility guarantees.

        Args:
          name: POSIX-style uppercase environment variable name (e.g. ELEVENLABS_API_KEY).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            "/api/experimental/secret",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "name": name,
                        "scope": scope,
                        "project_id": project_id,
                    },
                    secret_remove_params.SecretRemoveParams,
                ),
            ),
            cast_to=NoneType,
        )

    def set(
        self,
        *,
        name: EnvSecretName,
        scope: EnvSecretScope,
        value: str,
        project_id: ProjectID | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EnvSecretSummary:
        """
        Create or rotate a write-only environment secret in global or project scope.
        Experimental: may change without compatibility guarantees.

        Args:
          name: POSIX-style uppercase environment variable name (e.g. ELEVENLABS_API_KEY).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/api/experimental/secret",
            body=maybe_transform(
                {
                    "name": name,
                    "scope": scope,
                    "value": value,
                    "project_id": project_id,
                },
                secret_set_params.SecretSetParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[EnvSecretSummary]._unwrapper,
            ),
            cast_to=cast(Type[EnvSecretSummary], DataWrapper[EnvSecretSummary]),
        )


class AsyncSecretResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSecretResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/#accessing-raw-response-data-eg-headers
        """
        return AsyncSecretResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSecretResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/#with_streaming_response
        """
        return AsyncSecretResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        project_id: Optional[ProjectID] | Omit = omit,
        scope: Optional[EnvSecretScope] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SecretListResponse:
        """
        List stored environment secret metadata (names, scopes, timestamps). Secret
        values are never returned. Experimental: may change without compatibility
        guarantees.

        Args:
          project_id: Optional project ID to include project-scoped secrets alongside global secrets.

          scope: Optional scope filter: global or project.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/experimental/secret",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "project_id": project_id,
                        "scope": scope,
                    },
                    secret_list_params.SecretListParams,
                ),
                post_parser=DataWrapper[SecretListResponse]._unwrapper,
            ),
            cast_to=cast(Type[SecretListResponse], DataWrapper[SecretListResponse]),
        )

    async def remove(
        self,
        *,
        name: EnvSecretName,
        scope: EnvSecretScope,
        project_id: Optional[ProjectID] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a stored environment secret by name and scope. Experimental: may change
        without compatibility guarantees.

        Args:
          name: POSIX-style uppercase environment variable name (e.g. ELEVENLABS_API_KEY).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            "/api/experimental/secret",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "name": name,
                        "scope": scope,
                        "project_id": project_id,
                    },
                    secret_remove_params.SecretRemoveParams,
                ),
            ),
            cast_to=NoneType,
        )

    async def set(
        self,
        *,
        name: EnvSecretName,
        scope: EnvSecretScope,
        value: str,
        project_id: ProjectID | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EnvSecretSummary:
        """
        Create or rotate a write-only environment secret in global or project scope.
        Experimental: may change without compatibility guarantees.

        Args:
          name: POSIX-style uppercase environment variable name (e.g. ELEVENLABS_API_KEY).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/api/experimental/secret",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "scope": scope,
                    "value": value,
                    "project_id": project_id,
                },
                secret_set_params.SecretSetParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[EnvSecretSummary]._unwrapper,
            ),
            cast_to=cast(Type[EnvSecretSummary], DataWrapper[EnvSecretSummary]),
        )


class SecretResourceWithRawResponse:
    def __init__(self, secret: SecretResource) -> None:
        self._secret = secret

        self.list = to_raw_response_wrapper(
            secret.list,
        )
        self.remove = to_raw_response_wrapper(
            secret.remove,
        )
        self.set = to_raw_response_wrapper(
            secret.set,
        )


class AsyncSecretResourceWithRawResponse:
    def __init__(self, secret: AsyncSecretResource) -> None:
        self._secret = secret

        self.list = async_to_raw_response_wrapper(
            secret.list,
        )
        self.remove = async_to_raw_response_wrapper(
            secret.remove,
        )
        self.set = async_to_raw_response_wrapper(
            secret.set,
        )


class SecretResourceWithStreamingResponse:
    def __init__(self, secret: SecretResource) -> None:
        self._secret = secret

        self.list = to_streamed_response_wrapper(
            secret.list,
        )
        self.remove = to_streamed_response_wrapper(
            secret.remove,
        )
        self.set = to_streamed_response_wrapper(
            secret.set,
        )


class AsyncSecretResourceWithStreamingResponse:
    def __init__(self, secret: AsyncSecretResource) -> None:
        self._secret = secret

        self.list = async_to_streamed_response_wrapper(
            secret.list,
        )
        self.remove = async_to_streamed_response_wrapper(
            secret.remove,
        )
        self.set = async_to_streamed_response_wrapper(
            secret.set,
        )
