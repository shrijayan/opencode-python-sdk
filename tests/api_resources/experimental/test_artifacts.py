# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.experimental import (
    ArtifactGetResponse,
    ArtifactListResponse,
    ArtifactCreateResponse,
    ArtifactUpdateResponse,
    ArtifactProvidersResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestArtifacts:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.create(
            files={"foo": "string"},
            title="title",
        )
        assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.create(
            files={"foo": "string"},
            title="title",
            entry="entry",
            location={
                "directory": "string",
            },
            provider="provider",
            session_id="sessionID",
            visibility="local",
        )
        assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.create(
            files={"foo": "string"},
            title="title",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.create(
            files={"foo": "string"},
            title="title",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_update(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.update(
            artifact_id="artifactID",
            files={"foo": "string"},
        )
        assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.update(
            artifact_id="artifactID",
            files={"foo": "string"},
            entry="entry",
            location={
                "directory": "string",
            },
            session_id="sessionID",
            title="title",
        )
        assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.update(
            artifact_id="artifactID",
            files={"foo": "string"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.update(
            artifact_id="artifactID",
            files={"foo": "string"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            client.experimental.artifacts.with_raw_response.update(
                artifact_id="",
                files={"foo": "string"},
            )

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.list()
        assert_matches_type(ArtifactListResponse, artifact, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.list(
            location={
                "directory": "string",
            },
            provider="provider",
            session_id="sessionID",
        )
        assert_matches_type(ArtifactListResponse, artifact, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert_matches_type(ArtifactListResponse, artifact, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert_matches_type(ArtifactListResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.delete(
            artifact_id="artifactID",
        )
        assert artifact is None

    @parametrize
    def test_method_delete_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.delete(
            artifact_id="artifactID",
            location={
                "directory": "string",
            },
        )
        assert artifact is None

    @parametrize
    def test_raw_response_delete(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.delete(
            artifact_id="artifactID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert artifact is None

    @parametrize
    def test_streaming_response_delete(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.delete(
            artifact_id="artifactID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert artifact is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            client.experimental.artifacts.with_raw_response.delete(
                artifact_id="",
            )

    @parametrize
    def test_method_get(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.get(
            artifact_id="artifactID",
        )
        assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

    @parametrize
    def test_method_get_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.get(
            artifact_id="artifactID",
            location={
                "directory": "string",
            },
        )
        assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.get(
            artifact_id="artifactID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.get(
            artifact_id="artifactID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            client.experimental.artifacts.with_raw_response.get(
                artifact_id="",
            )

    @parametrize
    def test_method_providers(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.providers()
        assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

    @parametrize
    def test_method_providers_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.providers(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

    @parametrize
    def test_raw_response_providers(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.providers()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

    @parametrize
    def test_streaming_response_providers(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.providers() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_view(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.view(
            path="path",
            artifact_id="artifactID",
        )
        assert artifact is None

    @parametrize
    def test_method_view_with_all_params(self, client: Opencode) -> None:
        artifact = client.experimental.artifacts.view(
            path="path",
            artifact_id="artifactID",
            location={
                "directory": "string",
            },
        )
        assert artifact is None

    @parametrize
    def test_raw_response_view(self, client: Opencode) -> None:
        response = client.experimental.artifacts.with_raw_response.view(
            path="path",
            artifact_id="artifactID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = response.parse()
        assert artifact is None

    @parametrize
    def test_streaming_response_view(self, client: Opencode) -> None:
        with client.experimental.artifacts.with_streaming_response.view(
            path="path",
            artifact_id="artifactID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = response.parse()
            assert artifact is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_view(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            client.experimental.artifacts.with_raw_response.view(
                path="path",
                artifact_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path` but received ''"):
            client.experimental.artifacts.with_raw_response.view(
                path="",
                artifact_id="artifactID",
            )


class TestAsyncArtifacts:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.create(
            files={"foo": "string"},
            title="title",
        )
        assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.create(
            files={"foo": "string"},
            title="title",
            entry="entry",
            location={
                "directory": "string",
            },
            provider="provider",
            session_id="sessionID",
            visibility="local",
        )
        assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.create(
            files={"foo": "string"},
            title="title",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.create(
            files={"foo": "string"},
            title="title",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert_matches_type(ArtifactCreateResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_update(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.update(
            artifact_id="artifactID",
            files={"foo": "string"},
        )
        assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.update(
            artifact_id="artifactID",
            files={"foo": "string"},
            entry="entry",
            location={
                "directory": "string",
            },
            session_id="sessionID",
            title="title",
        )
        assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.update(
            artifact_id="artifactID",
            files={"foo": "string"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.update(
            artifact_id="artifactID",
            files={"foo": "string"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert_matches_type(ArtifactUpdateResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            await async_client.experimental.artifacts.with_raw_response.update(
                artifact_id="",
                files={"foo": "string"},
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.list()
        assert_matches_type(ArtifactListResponse, artifact, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.list(
            location={
                "directory": "string",
            },
            provider="provider",
            session_id="sessionID",
        )
        assert_matches_type(ArtifactListResponse, artifact, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert_matches_type(ArtifactListResponse, artifact, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert_matches_type(ArtifactListResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.delete(
            artifact_id="artifactID",
        )
        assert artifact is None

    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.delete(
            artifact_id="artifactID",
            location={
                "directory": "string",
            },
        )
        assert artifact is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.delete(
            artifact_id="artifactID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert artifact is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.delete(
            artifact_id="artifactID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert artifact is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            await async_client.experimental.artifacts.with_raw_response.delete(
                artifact_id="",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.get(
            artifact_id="artifactID",
        )
        assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

    @parametrize
    async def test_method_get_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.get(
            artifact_id="artifactID",
            location={
                "directory": "string",
            },
        )
        assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.get(
            artifact_id="artifactID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.get(
            artifact_id="artifactID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert_matches_type(ArtifactGetResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            await async_client.experimental.artifacts.with_raw_response.get(
                artifact_id="",
            )

    @parametrize
    async def test_method_providers(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.providers()
        assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

    @parametrize
    async def test_method_providers_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.providers(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

    @parametrize
    async def test_raw_response_providers(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.providers()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

    @parametrize
    async def test_streaming_response_providers(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.providers() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert_matches_type(ArtifactProvidersResponse, artifact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_view(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.view(
            path="path",
            artifact_id="artifactID",
        )
        assert artifact is None

    @parametrize
    async def test_method_view_with_all_params(self, async_client: AsyncOpencode) -> None:
        artifact = await async_client.experimental.artifacts.view(
            path="path",
            artifact_id="artifactID",
            location={
                "directory": "string",
            },
        )
        assert artifact is None

    @parametrize
    async def test_raw_response_view(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.artifacts.with_raw_response.view(
            path="path",
            artifact_id="artifactID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        artifact = await response.parse()
        assert artifact is None

    @parametrize
    async def test_streaming_response_view(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.artifacts.with_streaming_response.view(
            path="path",
            artifact_id="artifactID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            artifact = await response.parse()
            assert artifact is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_view(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `artifact_id` but received ''"):
            await async_client.experimental.artifacts.with_raw_response.view(
                path="path",
                artifact_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path` but received ''"):
            await async_client.experimental.artifacts.with_raw_response.view(
                path="",
                artifact_id="artifactID",
            )
