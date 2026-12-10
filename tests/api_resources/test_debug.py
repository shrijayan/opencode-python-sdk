# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types import DebugHeapDumpResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDebug:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_heap_dump(self, client: Opencode) -> None:
        debug = client.debug.heap_dump()
        assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

    @parametrize
    def test_method_heap_dump_with_all_params(self, client: Opencode) -> None:
        debug = client.debug.heap_dump(
            directory="directory",
        )
        assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

    @parametrize
    def test_raw_response_heap_dump(self, client: Opencode) -> None:
        response = client.debug.with_raw_response.heap_dump()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        debug = response.parse()
        assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

    @parametrize
    def test_streaming_response_heap_dump(self, client: Opencode) -> None:
        with client.debug.with_streaming_response.heap_dump() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            debug = response.parse()
            assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDebug:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_heap_dump(self, async_client: AsyncOpencode) -> None:
        debug = await async_client.debug.heap_dump()
        assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

    @parametrize
    async def test_method_heap_dump_with_all_params(self, async_client: AsyncOpencode) -> None:
        debug = await async_client.debug.heap_dump(
            directory="directory",
        )
        assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

    @parametrize
    async def test_raw_response_heap_dump(self, async_client: AsyncOpencode) -> None:
        response = await async_client.debug.with_raw_response.heap_dump()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        debug = await response.parse()
        assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

    @parametrize
    async def test_streaming_response_heap_dump(self, async_client: AsyncOpencode) -> None:
        async with async_client.debug.with_streaming_response.heap_dump() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            debug = await response.parse()
            assert_matches_type(DebugHeapDumpResponse, debug, path=["response"])

        assert cast(Any, response.is_closed) is True
