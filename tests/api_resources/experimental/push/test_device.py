# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import PushDevice, PushRegistered

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDevice:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Opencode) -> None:
        device = client.experimental.push.device.update(
            device_id="deviceID",
        )
        assert_matches_type(PushDevice, device, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Opencode) -> None:
        device = client.experimental.push.device.update(
            device_id="deviceID",
            paused=True,
            settings={
                "default": "all",
            },
        )
        assert_matches_type(PushDevice, device, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Opencode) -> None:
        response = client.experimental.push.device.with_raw_response.update(
            device_id="deviceID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        device = response.parse()
        assert_matches_type(PushDevice, device, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Opencode) -> None:
        with client.experimental.push.device.with_streaming_response.update(
            device_id="deviceID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            device = response.parse()
            assert_matches_type(PushDevice, device, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.experimental.push.device.with_raw_response.update(
                device_id="",
            )

    @parametrize
    def test_method_register(self, client: Opencode) -> None:
        device = client.experimental.push.device.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
        )
        assert_matches_type(PushRegistered, device, path=["response"])

    @parametrize
    def test_method_register_with_all_params(self, client: Opencode) -> None:
        device = client.experimental.push.device.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
            settings={
                "default": "all",
            },
        )
        assert_matches_type(PushRegistered, device, path=["response"])

    @parametrize
    def test_raw_response_register(self, client: Opencode) -> None:
        response = client.experimental.push.device.with_raw_response.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        device = response.parse()
        assert_matches_type(PushRegistered, device, path=["response"])

    @parametrize
    def test_streaming_response_register(self, client: Opencode) -> None:
        with client.experimental.push.device.with_streaming_response.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            device = response.parse()
            assert_matches_type(PushRegistered, device, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_register(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.experimental.push.device.with_raw_response.register(
                device_id="",
                callback_url="callbackURL",
                expires_at=0,
                name="name",
                platform="android",
                public_key="publicKey",
            )

    @parametrize
    def test_method_remove(self, client: Opencode) -> None:
        device = client.experimental.push.device.remove(
            "deviceID",
        )
        assert device is None

    @parametrize
    def test_raw_response_remove(self, client: Opencode) -> None:
        response = client.experimental.push.device.with_raw_response.remove(
            "deviceID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        device = response.parse()
        assert device is None

    @parametrize
    def test_streaming_response_remove(self, client: Opencode) -> None:
        with client.experimental.push.device.with_streaming_response.remove(
            "deviceID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            device = response.parse()
            assert device is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_remove(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.experimental.push.device.with_raw_response.remove(
                "",
            )


class TestAsyncDevice:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncOpencode) -> None:
        device = await async_client.experimental.push.device.update(
            device_id="deviceID",
        )
        assert_matches_type(PushDevice, device, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncOpencode) -> None:
        device = await async_client.experimental.push.device.update(
            device_id="deviceID",
            paused=True,
            settings={
                "default": "all",
            },
        )
        assert_matches_type(PushDevice, device, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.push.device.with_raw_response.update(
            device_id="deviceID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        device = await response.parse()
        assert_matches_type(PushDevice, device, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.push.device.with_streaming_response.update(
            device_id="deviceID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            device = await response.parse()
            assert_matches_type(PushDevice, device, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.experimental.push.device.with_raw_response.update(
                device_id="",
            )

    @parametrize
    async def test_method_register(self, async_client: AsyncOpencode) -> None:
        device = await async_client.experimental.push.device.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
        )
        assert_matches_type(PushRegistered, device, path=["response"])

    @parametrize
    async def test_method_register_with_all_params(self, async_client: AsyncOpencode) -> None:
        device = await async_client.experimental.push.device.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
            settings={
                "default": "all",
            },
        )
        assert_matches_type(PushRegistered, device, path=["response"])

    @parametrize
    async def test_raw_response_register(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.push.device.with_raw_response.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        device = await response.parse()
        assert_matches_type(PushRegistered, device, path=["response"])

    @parametrize
    async def test_streaming_response_register(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.push.device.with_streaming_response.register(
            device_id="deviceID",
            callback_url="callbackURL",
            expires_at=0,
            name="name",
            platform="android",
            public_key="publicKey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            device = await response.parse()
            assert_matches_type(PushRegistered, device, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_register(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.experimental.push.device.with_raw_response.register(
                device_id="",
                callback_url="callbackURL",
                expires_at=0,
                name="name",
                platform="android",
                public_key="publicKey",
            )

    @parametrize
    async def test_method_remove(self, async_client: AsyncOpencode) -> None:
        device = await async_client.experimental.push.device.remove(
            "deviceID",
        )
        assert device is None

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.push.device.with_raw_response.remove(
            "deviceID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        device = await response.parse()
        assert device is None

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.push.device.with_streaming_response.remove(
            "deviceID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            device = await response.parse()
            assert device is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_remove(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.experimental.push.device.with_raw_response.remove(
                "",
            )
