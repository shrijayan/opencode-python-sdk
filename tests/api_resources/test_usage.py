# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types import UsageLimitsResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUsage:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_limits(self, client: Opencode) -> None:
        usage = client.usage.limits()
        assert_matches_type(UsageLimitsResponse, usage, path=["response"])

    @parametrize
    def test_method_limits_with_all_params(self, client: Opencode) -> None:
        usage = client.usage.limits(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(UsageLimitsResponse, usage, path=["response"])

    @parametrize
    def test_raw_response_limits(self, client: Opencode) -> None:
        response = client.usage.with_raw_response.limits()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        usage = response.parse()
        assert_matches_type(UsageLimitsResponse, usage, path=["response"])

    @parametrize
    def test_streaming_response_limits(self, client: Opencode) -> None:
        with client.usage.with_streaming_response.limits() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            usage = response.parse()
            assert_matches_type(UsageLimitsResponse, usage, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncUsage:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_limits(self, async_client: AsyncOpencode) -> None:
        usage = await async_client.usage.limits()
        assert_matches_type(UsageLimitsResponse, usage, path=["response"])

    @parametrize
    async def test_method_limits_with_all_params(self, async_client: AsyncOpencode) -> None:
        usage = await async_client.usage.limits(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(UsageLimitsResponse, usage, path=["response"])

    @parametrize
    async def test_raw_response_limits(self, async_client: AsyncOpencode) -> None:
        response = await async_client.usage.with_raw_response.limits()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        usage = await response.parse()
        assert_matches_type(UsageLimitsResponse, usage, path=["response"])

    @parametrize
    async def test_streaming_response_limits(self, async_client: AsyncOpencode) -> None:
        async with async_client.usage.with_streaming_response.limits() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            usage = await response.parse()
            assert_matches_type(UsageLimitsResponse, usage, path=["response"])

        assert cast(Any, response.is_closed) is True
