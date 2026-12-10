# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import PushBell

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSession:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_remove(self, client: Opencode) -> None:
        session = client.experimental.push.device.session.remove(
            session_id="sessionID",
            device_id="deviceID",
        )
        assert session is None

    @parametrize
    def test_raw_response_remove(self, client: Opencode) -> None:
        response = client.experimental.push.device.session.with_raw_response.remove(
            session_id="sessionID",
            device_id="deviceID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_remove(self, client: Opencode) -> None:
        with client.experimental.push.device.session.with_streaming_response.remove(
            session_id="sessionID",
            device_id="deviceID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_remove(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.experimental.push.device.session.with_raw_response.remove(
                session_id="sessionID",
                device_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `session_id` but received ''"):
            client.experimental.push.device.session.with_raw_response.remove(
                session_id="",
                device_id="deviceID",
            )

    @parametrize
    def test_method_set(self, client: Opencode) -> None:
        session = client.experimental.push.device.session.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
        )
        assert_matches_type(PushBell, session, path=["response"])

    @parametrize
    def test_method_set_with_all_params(self, client: Opencode) -> None:
        session = client.experimental.push.device.session.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
            until=0,
        )
        assert_matches_type(PushBell, session, path=["response"])

    @parametrize
    def test_raw_response_set(self, client: Opencode) -> None:
        response = client.experimental.push.device.session.with_raw_response.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(PushBell, session, path=["response"])

    @parametrize
    def test_streaming_response_set(self, client: Opencode) -> None:
        with client.experimental.push.device.session.with_streaming_response.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(PushBell, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_set(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.experimental.push.device.session.with_raw_response.set(
                session_id="sessionID",
                device_id="",
                level="all",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `session_id` but received ''"):
            client.experimental.push.device.session.with_raw_response.set(
                session_id="",
                device_id="deviceID",
                level="all",
            )


class TestAsyncSession:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_remove(self, async_client: AsyncOpencode) -> None:
        session = await async_client.experimental.push.device.session.remove(
            session_id="sessionID",
            device_id="deviceID",
        )
        assert session is None

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.push.device.session.with_raw_response.remove(
            session_id="sessionID",
            device_id="deviceID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.push.device.session.with_streaming_response.remove(
            session_id="sessionID",
            device_id="deviceID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_remove(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.experimental.push.device.session.with_raw_response.remove(
                session_id="sessionID",
                device_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `session_id` but received ''"):
            await async_client.experimental.push.device.session.with_raw_response.remove(
                session_id="",
                device_id="deviceID",
            )

    @parametrize
    async def test_method_set(self, async_client: AsyncOpencode) -> None:
        session = await async_client.experimental.push.device.session.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
        )
        assert_matches_type(PushBell, session, path=["response"])

    @parametrize
    async def test_method_set_with_all_params(self, async_client: AsyncOpencode) -> None:
        session = await async_client.experimental.push.device.session.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
            until=0,
        )
        assert_matches_type(PushBell, session, path=["response"])

    @parametrize
    async def test_raw_response_set(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.push.device.session.with_raw_response.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(PushBell, session, path=["response"])

    @parametrize
    async def test_streaming_response_set(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.push.device.session.with_streaming_response.set(
            session_id="sessionID",
            device_id="deviceID",
            level="all",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(PushBell, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_set(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.experimental.push.device.session.with_raw_response.set(
                session_id="sessionID",
                device_id="",
                level="all",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `session_id` but received ''"):
            await async_client.experimental.push.device.session.with_raw_response.set(
                session_id="",
                device_id="deviceID",
                level="all",
            )
