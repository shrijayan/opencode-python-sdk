# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.mcp import AppCallResponse, AppResourceResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestApp:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_call(self, client: Opencode) -> None:
        app = client.mcp.app.call(
            server="server",
            name="name",
            session_id="sessionID",
        )
        assert_matches_type(AppCallResponse, app, path=["response"])

    @parametrize
    def test_method_call_with_all_params(self, client: Opencode) -> None:
        app = client.mcp.app.call(
            server="server",
            name="name",
            session_id="sessionID",
            arguments={"foo": {}},
            location={
                "directory": "string",
            },
        )
        assert_matches_type(AppCallResponse, app, path=["response"])

    @parametrize
    def test_raw_response_call(self, client: Opencode) -> None:
        response = client.mcp.app.with_raw_response.call(
            server="server",
            name="name",
            session_id="sessionID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        app = response.parse()
        assert_matches_type(AppCallResponse, app, path=["response"])

    @parametrize
    def test_streaming_response_call(self, client: Opencode) -> None:
        with client.mcp.app.with_streaming_response.call(
            server="server",
            name="name",
            session_id="sessionID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            app = response.parse()
            assert_matches_type(AppCallResponse, app, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_call(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `server` but received ''"):
            client.mcp.app.with_raw_response.call(
                server="",
                name="name",
                session_id="sessionID",
            )

    @parametrize
    def test_method_resource(self, client: Opencode) -> None:
        app = client.mcp.app.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
        )
        assert_matches_type(AppResourceResponse, app, path=["response"])

    @parametrize
    def test_method_resource_with_all_params(self, client: Opencode) -> None:
        app = client.mcp.app.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
            location={
                "directory": "string",
            },
        )
        assert_matches_type(AppResourceResponse, app, path=["response"])

    @parametrize
    def test_raw_response_resource(self, client: Opencode) -> None:
        response = client.mcp.app.with_raw_response.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        app = response.parse()
        assert_matches_type(AppResourceResponse, app, path=["response"])

    @parametrize
    def test_streaming_response_resource(self, client: Opencode) -> None:
        with client.mcp.app.with_streaming_response.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            app = response.parse()
            assert_matches_type(AppResourceResponse, app, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_resource(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `server` but received ''"):
            client.mcp.app.with_raw_response.resource(
                server="",
                session_id="sessionID",
                uri="uri",
            )


class TestAsyncApp:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_call(self, async_client: AsyncOpencode) -> None:
        app = await async_client.mcp.app.call(
            server="server",
            name="name",
            session_id="sessionID",
        )
        assert_matches_type(AppCallResponse, app, path=["response"])

    @parametrize
    async def test_method_call_with_all_params(self, async_client: AsyncOpencode) -> None:
        app = await async_client.mcp.app.call(
            server="server",
            name="name",
            session_id="sessionID",
            arguments={"foo": {}},
            location={
                "directory": "string",
            },
        )
        assert_matches_type(AppCallResponse, app, path=["response"])

    @parametrize
    async def test_raw_response_call(self, async_client: AsyncOpencode) -> None:
        response = await async_client.mcp.app.with_raw_response.call(
            server="server",
            name="name",
            session_id="sessionID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        app = await response.parse()
        assert_matches_type(AppCallResponse, app, path=["response"])

    @parametrize
    async def test_streaming_response_call(self, async_client: AsyncOpencode) -> None:
        async with async_client.mcp.app.with_streaming_response.call(
            server="server",
            name="name",
            session_id="sessionID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            app = await response.parse()
            assert_matches_type(AppCallResponse, app, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_call(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `server` but received ''"):
            await async_client.mcp.app.with_raw_response.call(
                server="",
                name="name",
                session_id="sessionID",
            )

    @parametrize
    async def test_method_resource(self, async_client: AsyncOpencode) -> None:
        app = await async_client.mcp.app.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
        )
        assert_matches_type(AppResourceResponse, app, path=["response"])

    @parametrize
    async def test_method_resource_with_all_params(self, async_client: AsyncOpencode) -> None:
        app = await async_client.mcp.app.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
            location={
                "directory": "string",
            },
        )
        assert_matches_type(AppResourceResponse, app, path=["response"])

    @parametrize
    async def test_raw_response_resource(self, async_client: AsyncOpencode) -> None:
        response = await async_client.mcp.app.with_raw_response.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        app = await response.parse()
        assert_matches_type(AppResourceResponse, app, path=["response"])

    @parametrize
    async def test_streaming_response_resource(self, async_client: AsyncOpencode) -> None:
        async with async_client.mcp.app.with_streaming_response.resource(
            server="server",
            session_id="sessionID",
            uri="uri",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            app = await response.parse()
            assert_matches_type(AppResourceResponse, app, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_resource(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `server` but received ''"):
            await async_client.mcp.app.with_raw_response.resource(
                server="",
                session_id="sessionID",
                uri="uri",
            )
