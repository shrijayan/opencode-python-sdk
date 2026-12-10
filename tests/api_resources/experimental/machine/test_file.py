# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import MachineFileTicket
from opencode.types.experimental.machine import FileListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFile:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        file = client.experimental.machine.file.list(
            path="path",
        )
        assert_matches_type(FileListResponse, file, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.experimental.machine.file.with_raw_response.list(
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(FileListResponse, file, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.experimental.machine.file.with_streaming_response.list(
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(FileListResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_read(self, client: Opencode) -> None:
        file = client.experimental.machine.file.read(
            path="path",
        )
        assert file is None

    @parametrize
    def test_method_read_with_all_params(self, client: Opencode) -> None:
        file = client.experimental.machine.file.read(
            path="path",
            ticket="ticket",
        )
        assert file is None

    @parametrize
    def test_raw_response_read(self, client: Opencode) -> None:
        response = client.experimental.machine.file.with_raw_response.read(
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert file is None

    @parametrize
    def test_streaming_response_read(self, client: Opencode) -> None:
        with client.experimental.machine.file.with_streaming_response.read(
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert file is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_ticket(self, client: Opencode) -> None:
        file = client.experimental.machine.file.ticket(
            path="path",
        )
        assert_matches_type(MachineFileTicket, file, path=["response"])

    @parametrize
    def test_raw_response_ticket(self, client: Opencode) -> None:
        response = client.experimental.machine.file.with_raw_response.ticket(
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(MachineFileTicket, file, path=["response"])

    @parametrize
    def test_streaming_response_ticket(self, client: Opencode) -> None:
        with client.experimental.machine.file.with_streaming_response.ticket(
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(MachineFileTicket, file, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncFile:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        file = await async_client.experimental.machine.file.list(
            path="path",
        )
        assert_matches_type(FileListResponse, file, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.file.with_raw_response.list(
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(FileListResponse, file, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.file.with_streaming_response.list(
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(FileListResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_read(self, async_client: AsyncOpencode) -> None:
        file = await async_client.experimental.machine.file.read(
            path="path",
        )
        assert file is None

    @parametrize
    async def test_method_read_with_all_params(self, async_client: AsyncOpencode) -> None:
        file = await async_client.experimental.machine.file.read(
            path="path",
            ticket="ticket",
        )
        assert file is None

    @parametrize
    async def test_raw_response_read(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.file.with_raw_response.read(
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert file is None

    @parametrize
    async def test_streaming_response_read(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.file.with_streaming_response.read(
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert file is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_ticket(self, async_client: AsyncOpencode) -> None:
        file = await async_client.experimental.machine.file.ticket(
            path="path",
        )
        assert_matches_type(MachineFileTicket, file, path=["response"])

    @parametrize
    async def test_raw_response_ticket(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.file.with_raw_response.ticket(
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(MachineFileTicket, file, path=["response"])

    @parametrize
    async def test_streaming_response_ticket(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.file.with_streaming_response.ticket(
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(MachineFileTicket, file, path=["response"])

        assert cast(Any, response.is_closed) is True
