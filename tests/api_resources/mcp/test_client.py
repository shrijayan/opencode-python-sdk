# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.mcp import ClientTokenResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestClient:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_token(self, client: Opencode) -> None:
        client_ = client.mcp.client.token(
            name="name",
        )
        assert_matches_type(ClientTokenResponse, client_, path=["response"])

    @parametrize
    def test_method_token_with_all_params(self, client: Opencode) -> None:
        client_ = client.mcp.client.token(
            name="name",
            location={
                "directory": "string",
            },
            x_opencode_ticket="x-opencode-ticket",
        )
        assert_matches_type(ClientTokenResponse, client_, path=["response"])

    @parametrize
    def test_raw_response_token(self, client: Opencode) -> None:
        response = client.mcp.client.with_raw_response.token(
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        client_ = response.parse()
        assert_matches_type(ClientTokenResponse, client_, path=["response"])

    @parametrize
    def test_streaming_response_token(self, client: Opencode) -> None:
        with client.mcp.client.with_streaming_response.token(
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            client_ = response.parse()
            assert_matches_type(ClientTokenResponse, client_, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncClient:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_token(self, async_client: AsyncOpencode) -> None:
        client = await async_client.mcp.client.token(
            name="name",
        )
        assert_matches_type(ClientTokenResponse, client, path=["response"])

    @parametrize
    async def test_method_token_with_all_params(self, async_client: AsyncOpencode) -> None:
        client = await async_client.mcp.client.token(
            name="name",
            location={
                "directory": "string",
            },
            x_opencode_ticket="x-opencode-ticket",
        )
        assert_matches_type(ClientTokenResponse, client, path=["response"])

    @parametrize
    async def test_raw_response_token(self, async_client: AsyncOpencode) -> None:
        response = await async_client.mcp.client.with_raw_response.token(
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        client = await response.parse()
        assert_matches_type(ClientTokenResponse, client, path=["response"])

    @parametrize
    async def test_streaming_response_token(self, async_client: AsyncOpencode) -> None:
        async with async_client.mcp.client.with_streaming_response.token(
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            client = await response.parse()
            assert_matches_type(ClientTokenResponse, client, path=["response"])

        assert cast(Any, response.is_closed) is True
