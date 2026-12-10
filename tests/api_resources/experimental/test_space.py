# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.experimental import SpaceSyncResponse, SpaceWriteResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSpace:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_reset(self, client: Opencode) -> None:
        space = client.experimental.space.reset()
        assert space is None

    @parametrize
    def test_raw_response_reset(self, client: Opencode) -> None:
        response = client.experimental.space.with_raw_response.reset()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = response.parse()
        assert space is None

    @parametrize
    def test_streaming_response_reset(self, client: Opencode) -> None:
        with client.experimental.space.with_streaming_response.reset() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = response.parse()
            assert space is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_subscribe(self, client: Opencode) -> None:
        space = client.experimental.space.subscribe(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
            stream="stream",
        )
        assert space is None

    @parametrize
    def test_raw_response_subscribe(self, client: Opencode) -> None:
        response = client.experimental.space.with_raw_response.subscribe(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
            stream="stream",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = response.parse()
        assert space is None

    @parametrize
    def test_streaming_response_subscribe(self, client: Opencode) -> None:
        with client.experimental.space.with_streaming_response.subscribe(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
            stream="stream",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = response.parse()
            assert space is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_sync(self, client: Opencode) -> None:
        space = client.experimental.space.sync(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
        )
        assert_matches_type(SpaceSyncResponse, space, path=["response"])

    @parametrize
    def test_raw_response_sync(self, client: Opencode) -> None:
        response = client.experimental.space.with_raw_response.sync(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = response.parse()
        assert_matches_type(SpaceSyncResponse, space, path=["response"])

    @parametrize
    def test_streaming_response_sync(self, client: Opencode) -> None:
        with client.experimental.space.with_streaming_response.sync(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = response.parse()
            assert_matches_type(SpaceSyncResponse, space, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_unsubscribe(self, client: Opencode) -> None:
        space = client.experimental.space.unsubscribe(
            spaces=["string"],
            stream="stream",
        )
        assert space is None

    @parametrize
    def test_raw_response_unsubscribe(self, client: Opencode) -> None:
        response = client.experimental.space.with_raw_response.unsubscribe(
            spaces=["string"],
            stream="stream",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = response.parse()
        assert space is None

    @parametrize
    def test_streaming_response_unsubscribe(self, client: Opencode) -> None:
        with client.experimental.space.with_streaming_response.unsubscribe(
            spaces=["string"],
            stream="stream",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = response.parse()
            assert space is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_write(self, client: Opencode) -> None:
        space = client.experimental.space.write(
            changes=[
                {
                    "key": "string",
                    "space": "string",
                    "value": "string",
                }
            ],
        )
        assert_matches_type(SpaceWriteResponse, space, path=["response"])

    @parametrize
    def test_raw_response_write(self, client: Opencode) -> None:
        response = client.experimental.space.with_raw_response.write(
            changes=[
                {
                    "key": "string",
                    "space": "string",
                    "value": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = response.parse()
        assert_matches_type(SpaceWriteResponse, space, path=["response"])

    @parametrize
    def test_streaming_response_write(self, client: Opencode) -> None:
        with client.experimental.space.with_streaming_response.write(
            changes=[
                {
                    "key": "string",
                    "space": "string",
                    "value": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = response.parse()
            assert_matches_type(SpaceWriteResponse, space, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSpace:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_reset(self, async_client: AsyncOpencode) -> None:
        space = await async_client.experimental.space.reset()
        assert space is None

    @parametrize
    async def test_raw_response_reset(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.space.with_raw_response.reset()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = await response.parse()
        assert space is None

    @parametrize
    async def test_streaming_response_reset(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.space.with_streaming_response.reset() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = await response.parse()
            assert space is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_subscribe(self, async_client: AsyncOpencode) -> None:
        space = await async_client.experimental.space.subscribe(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
            stream="stream",
        )
        assert space is None

    @parametrize
    async def test_raw_response_subscribe(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.space.with_raw_response.subscribe(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
            stream="stream",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = await response.parse()
        assert space is None

    @parametrize
    async def test_streaming_response_subscribe(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.space.with_streaming_response.subscribe(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
            stream="stream",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = await response.parse()
            assert space is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_sync(self, async_client: AsyncOpencode) -> None:
        space = await async_client.experimental.space.sync(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
        )
        assert_matches_type(SpaceSyncResponse, space, path=["response"])

    @parametrize
    async def test_raw_response_sync(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.space.with_raw_response.sync(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = await response.parse()
        assert_matches_type(SpaceSyncResponse, space, path=["response"])

    @parametrize
    async def test_streaming_response_sync(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.space.with_streaming_response.sync(
            spaces=[
                {
                    "cursor": "string",
                    "space": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = await response.parse()
            assert_matches_type(SpaceSyncResponse, space, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_unsubscribe(self, async_client: AsyncOpencode) -> None:
        space = await async_client.experimental.space.unsubscribe(
            spaces=["string"],
            stream="stream",
        )
        assert space is None

    @parametrize
    async def test_raw_response_unsubscribe(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.space.with_raw_response.unsubscribe(
            spaces=["string"],
            stream="stream",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = await response.parse()
        assert space is None

    @parametrize
    async def test_streaming_response_unsubscribe(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.space.with_streaming_response.unsubscribe(
            spaces=["string"],
            stream="stream",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = await response.parse()
            assert space is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_write(self, async_client: AsyncOpencode) -> None:
        space = await async_client.experimental.space.write(
            changes=[
                {
                    "key": "string",
                    "space": "string",
                    "value": "string",
                }
            ],
        )
        assert_matches_type(SpaceWriteResponse, space, path=["response"])

    @parametrize
    async def test_raw_response_write(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.space.with_raw_response.write(
            changes=[
                {
                    "key": "string",
                    "space": "string",
                    "value": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        space = await response.parse()
        assert_matches_type(SpaceWriteResponse, space, path=["response"])

    @parametrize
    async def test_streaming_response_write(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.space.with_streaming_response.write(
            changes=[
                {
                    "key": "string",
                    "space": "string",
                    "value": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            space = await response.parse()
            assert_matches_type(SpaceWriteResponse, space, path=["response"])

        assert cast(Any, response.is_closed) is True
