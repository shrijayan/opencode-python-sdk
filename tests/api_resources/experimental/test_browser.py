# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.experimental import BrowserTunnelResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBrowser:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_tunnel(self, client: Opencode) -> None:
        browser = client.experimental.browser.tunnel()
        assert_matches_type(BrowserTunnelResponse, browser, path=["response"])

    @parametrize
    def test_raw_response_tunnel(self, client: Opencode) -> None:
        response = client.experimental.browser.with_raw_response.tunnel()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = response.parse()
        assert_matches_type(BrowserTunnelResponse, browser, path=["response"])

    @parametrize
    def test_streaming_response_tunnel(self, client: Opencode) -> None:
        with client.experimental.browser.with_streaming_response.tunnel() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = response.parse()
            assert_matches_type(BrowserTunnelResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncBrowser:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_tunnel(self, async_client: AsyncOpencode) -> None:
        browser = await async_client.experimental.browser.tunnel()
        assert_matches_type(BrowserTunnelResponse, browser, path=["response"])

    @parametrize
    async def test_raw_response_tunnel(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.browser.with_raw_response.tunnel()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        browser = await response.parse()
        assert_matches_type(BrowserTunnelResponse, browser, path=["response"])

    @parametrize
    async def test_streaming_response_tunnel(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.browser.with_streaming_response.tunnel() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            browser = await response.parse()
            assert_matches_type(BrowserTunnelResponse, browser, path=["response"])

        assert cast(Any, response.is_closed) is True
