# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import PushSettings

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSettings:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_set(self, client: Opencode) -> None:
        setting = client.experimental.push.settings.set(
            paused=True,
        )
        assert_matches_type(PushSettings, setting, path=["response"])

    @parametrize
    def test_method_set_with_all_params(self, client: Opencode) -> None:
        setting = client.experimental.push.settings.set(
            paused=True,
            until=0,
        )
        assert_matches_type(PushSettings, setting, path=["response"])

    @parametrize
    def test_raw_response_set(self, client: Opencode) -> None:
        response = client.experimental.push.settings.with_raw_response.set(
            paused=True,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        setting = response.parse()
        assert_matches_type(PushSettings, setting, path=["response"])

    @parametrize
    def test_streaming_response_set(self, client: Opencode) -> None:
        with client.experimental.push.settings.with_streaming_response.set(
            paused=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            setting = response.parse()
            assert_matches_type(PushSettings, setting, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSettings:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_set(self, async_client: AsyncOpencode) -> None:
        setting = await async_client.experimental.push.settings.set(
            paused=True,
        )
        assert_matches_type(PushSettings, setting, path=["response"])

    @parametrize
    async def test_method_set_with_all_params(self, async_client: AsyncOpencode) -> None:
        setting = await async_client.experimental.push.settings.set(
            paused=True,
            until=0,
        )
        assert_matches_type(PushSettings, setting, path=["response"])

    @parametrize
    async def test_raw_response_set(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.push.settings.with_raw_response.set(
            paused=True,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        setting = await response.parse()
        assert_matches_type(PushSettings, setting, path=["response"])

    @parametrize
    async def test_streaming_response_set(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.push.settings.with_streaming_response.set(
            paused=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            setting = await response.parse()
            assert_matches_type(PushSettings, setting, path=["response"])

        assert cast(Any, response.is_closed) is True
