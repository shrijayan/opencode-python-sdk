# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import EnvSecretSummary
from opencode.types.experimental import SecretListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSecret:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        secret = client.experimental.secret.list()
        assert_matches_type(SecretListResponse, secret, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Opencode) -> None:
        secret = client.experimental.secret.list(
            project_id="projectID",
            scope="global",
        )
        assert_matches_type(SecretListResponse, secret, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.experimental.secret.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        secret = response.parse()
        assert_matches_type(SecretListResponse, secret, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.experimental.secret.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            secret = response.parse()
            assert_matches_type(SecretListResponse, secret, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_remove(self, client: Opencode) -> None:
        secret = client.experimental.secret.remove(
            name="name",
            scope="global",
        )
        assert secret is None

    @parametrize
    def test_method_remove_with_all_params(self, client: Opencode) -> None:
        secret = client.experimental.secret.remove(
            name="name",
            scope="global",
            project_id="projectID",
        )
        assert secret is None

    @parametrize
    def test_raw_response_remove(self, client: Opencode) -> None:
        response = client.experimental.secret.with_raw_response.remove(
            name="name",
            scope="global",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        secret = response.parse()
        assert secret is None

    @parametrize
    def test_streaming_response_remove(self, client: Opencode) -> None:
        with client.experimental.secret.with_streaming_response.remove(
            name="name",
            scope="global",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            secret = response.parse()
            assert secret is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_set(self, client: Opencode) -> None:
        secret = client.experimental.secret.set(
            name="name",
            scope="global",
            value="value",
        )
        assert_matches_type(EnvSecretSummary, secret, path=["response"])

    @parametrize
    def test_method_set_with_all_params(self, client: Opencode) -> None:
        secret = client.experimental.secret.set(
            name="name",
            scope="global",
            value="value",
            project_id="projectID",
        )
        assert_matches_type(EnvSecretSummary, secret, path=["response"])

    @parametrize
    def test_raw_response_set(self, client: Opencode) -> None:
        response = client.experimental.secret.with_raw_response.set(
            name="name",
            scope="global",
            value="value",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        secret = response.parse()
        assert_matches_type(EnvSecretSummary, secret, path=["response"])

    @parametrize
    def test_streaming_response_set(self, client: Opencode) -> None:
        with client.experimental.secret.with_streaming_response.set(
            name="name",
            scope="global",
            value="value",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            secret = response.parse()
            assert_matches_type(EnvSecretSummary, secret, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSecret:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        secret = await async_client.experimental.secret.list()
        assert_matches_type(SecretListResponse, secret, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncOpencode) -> None:
        secret = await async_client.experimental.secret.list(
            project_id="projectID",
            scope="global",
        )
        assert_matches_type(SecretListResponse, secret, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.secret.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        secret = await response.parse()
        assert_matches_type(SecretListResponse, secret, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.secret.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            secret = await response.parse()
            assert_matches_type(SecretListResponse, secret, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_remove(self, async_client: AsyncOpencode) -> None:
        secret = await async_client.experimental.secret.remove(
            name="name",
            scope="global",
        )
        assert secret is None

    @parametrize
    async def test_method_remove_with_all_params(self, async_client: AsyncOpencode) -> None:
        secret = await async_client.experimental.secret.remove(
            name="name",
            scope="global",
            project_id="projectID",
        )
        assert secret is None

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.secret.with_raw_response.remove(
            name="name",
            scope="global",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        secret = await response.parse()
        assert secret is None

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.secret.with_streaming_response.remove(
            name="name",
            scope="global",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            secret = await response.parse()
            assert secret is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_set(self, async_client: AsyncOpencode) -> None:
        secret = await async_client.experimental.secret.set(
            name="name",
            scope="global",
            value="value",
        )
        assert_matches_type(EnvSecretSummary, secret, path=["response"])

    @parametrize
    async def test_method_set_with_all_params(self, async_client: AsyncOpencode) -> None:
        secret = await async_client.experimental.secret.set(
            name="name",
            scope="global",
            value="value",
            project_id="projectID",
        )
        assert_matches_type(EnvSecretSummary, secret, path=["response"])

    @parametrize
    async def test_raw_response_set(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.secret.with_raw_response.set(
            name="name",
            scope="global",
            value="value",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        secret = await response.parse()
        assert_matches_type(EnvSecretSummary, secret, path=["response"])

    @parametrize
    async def test_streaming_response_set(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.secret.with_streaming_response.set(
            name="name",
            scope="global",
            value="value",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            secret = await response.parse()
            assert_matches_type(EnvSecretSummary, secret, path=["response"])

        assert cast(Any, response.is_closed) is True
