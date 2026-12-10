# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types import FlagGetResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFlag:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_get(self, client: Opencode) -> None:
        flag = client.flag.get()
        assert_matches_type(FlagGetResponse, flag, path=["response"])

    @parametrize
    def test_method_get_with_all_params(self, client: Opencode) -> None:
        flag = client.flag.get(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(FlagGetResponse, flag, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Opencode) -> None:
        response = client.flag.with_raw_response.get()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flag = response.parse()
        assert_matches_type(FlagGetResponse, flag, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Opencode) -> None:
        with client.flag.with_streaming_response.get() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            flag = response.parse()
            assert_matches_type(FlagGetResponse, flag, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncFlag:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_get(self, async_client: AsyncOpencode) -> None:
        flag = await async_client.flag.get()
        assert_matches_type(FlagGetResponse, flag, path=["response"])

    @parametrize
    async def test_method_get_with_all_params(self, async_client: AsyncOpencode) -> None:
        flag = await async_client.flag.get(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(FlagGetResponse, flag, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncOpencode) -> None:
        response = await async_client.flag.with_raw_response.get()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flag = await response.parse()
        assert_matches_type(FlagGetResponse, flag, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncOpencode) -> None:
        async with async_client.flag.with_streaming_response.get() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            flag = await response.parse()
            assert_matches_type(FlagGetResponse, flag, path=["response"])

        assert cast(Any, response.is_closed) is True
