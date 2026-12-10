# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import MachineInvite, MachineUpdateResult
from opencode.types.experimental import MachineListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMachine:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Opencode) -> None:
        machine = client.experimental.machine.update(
            name="name",
        )
        assert_matches_type(MachineUpdateResult, machine, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Opencode) -> None:
        machine = client.experimental.machine.update(
            name="name",
            mode="drain",
            version="version",
        )
        assert_matches_type(MachineUpdateResult, machine, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Opencode) -> None:
        response = client.experimental.machine.with_raw_response.update(
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = response.parse()
        assert_matches_type(MachineUpdateResult, machine, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Opencode) -> None:
        with client.experimental.machine.with_streaming_response.update(
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = response.parse()
            assert_matches_type(MachineUpdateResult, machine, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.experimental.machine.with_raw_response.update(
                name="",
            )

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        machine = client.experimental.machine.list()
        assert_matches_type(MachineListResponse, machine, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.experimental.machine.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = response.parse()
        assert_matches_type(MachineListResponse, machine, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.experimental.machine.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = response.parse()
            assert_matches_type(MachineListResponse, machine, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_add(self, client: Opencode) -> None:
        machine = client.experimental.machine.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
        )
        assert_matches_type(MachineInvite, machine, path=["response"])

    @parametrize
    def test_method_add_with_all_params(self, client: Opencode) -> None:
        machine = client.experimental.machine.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
            replace=True,
        )
        assert_matches_type(MachineInvite, machine, path=["response"])

    @parametrize
    def test_raw_response_add(self, client: Opencode) -> None:
        response = client.experimental.machine.with_raw_response.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = response.parse()
        assert_matches_type(MachineInvite, machine, path=["response"])

    @parametrize
    def test_streaming_response_add(self, client: Opencode) -> None:
        with client.experimental.machine.with_streaming_response.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = response.parse()
            assert_matches_type(MachineInvite, machine, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_remove(self, client: Opencode) -> None:
        machine = client.experimental.machine.remove(
            "name",
        )
        assert machine is None

    @parametrize
    def test_raw_response_remove(self, client: Opencode) -> None:
        response = client.experimental.machine.with_raw_response.remove(
            "name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = response.parse()
        assert machine is None

    @parametrize
    def test_streaming_response_remove(self, client: Opencode) -> None:
        with client.experimental.machine.with_streaming_response.remove(
            "name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = response.parse()
            assert machine is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_remove(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.experimental.machine.with_raw_response.remove(
                "",
            )


class TestAsyncMachine:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncOpencode) -> None:
        machine = await async_client.experimental.machine.update(
            name="name",
        )
        assert_matches_type(MachineUpdateResult, machine, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncOpencode) -> None:
        machine = await async_client.experimental.machine.update(
            name="name",
            mode="drain",
            version="version",
        )
        assert_matches_type(MachineUpdateResult, machine, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.with_raw_response.update(
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = await response.parse()
        assert_matches_type(MachineUpdateResult, machine, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.with_streaming_response.update(
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = await response.parse()
            assert_matches_type(MachineUpdateResult, machine, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.experimental.machine.with_raw_response.update(
                name="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        machine = await async_client.experimental.machine.list()
        assert_matches_type(MachineListResponse, machine, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = await response.parse()
        assert_matches_type(MachineListResponse, machine, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = await response.parse()
            assert_matches_type(MachineListResponse, machine, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_add(self, async_client: AsyncOpencode) -> None:
        machine = await async_client.experimental.machine.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
        )
        assert_matches_type(MachineInvite, machine, path=["response"])

    @parametrize
    async def test_method_add_with_all_params(self, async_client: AsyncOpencode) -> None:
        machine = await async_client.experimental.machine.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
            replace=True,
        )
        assert_matches_type(MachineInvite, machine, path=["response"])

    @parametrize
    async def test_raw_response_add(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.with_raw_response.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = await response.parse()
        assert_matches_type(MachineInvite, machine, path=["response"])

    @parametrize
    async def test_streaming_response_add(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.with_streaming_response.add(
            name="name",
            reach=[
                {
                    "type": "url",
                    "url": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = await response.parse()
            assert_matches_type(MachineInvite, machine, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_remove(self, async_client: AsyncOpencode) -> None:
        machine = await async_client.experimental.machine.remove(
            "name",
        )
        assert machine is None

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.machine.with_raw_response.remove(
            "name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        machine = await response.parse()
        assert machine is None

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.machine.with_streaming_response.remove(
            "name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            machine = await response.parse()
            assert machine is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_remove(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.experimental.machine.with_raw_response.remove(
                "",
            )
