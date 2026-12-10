# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import AutomationInfo
from opencode.types.experimental import AutomationListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAutomation:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Opencode) -> None:
        automation = client.experimental.automation.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Opencode) -> None:
        automation = client.experimental.automation.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
            directory="directory",
            expires="expires",
            session_id="sessionID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        automation = client.experimental.automation.list()
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Opencode) -> None:
        automation = client.experimental.automation.list(
            directory="directory",
            session_id="sessionID",
        )
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationListResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Opencode) -> None:
        automation = client.experimental.automation.delete(
            "automationID",
        )
        assert automation is None

    @parametrize
    def test_raw_response_delete(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.delete(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert automation is None

    @parametrize
    def test_streaming_response_delete(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.delete(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert automation is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.experimental.automation.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_get(self, client: Opencode) -> None:
        automation = client.experimental.automation.get(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.get(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.get(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.experimental.automation.with_raw_response.get(
                "",
            )

    @parametrize
    def test_method_pause(self, client: Opencode) -> None:
        automation = client.experimental.automation.pause(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_raw_response_pause(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.pause(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_streaming_response_pause(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.pause(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_pause(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.experimental.automation.with_raw_response.pause(
                "",
            )

    @parametrize
    def test_method_resume(self, client: Opencode) -> None:
        automation = client.experimental.automation.resume(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_raw_response_resume(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.resume(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_streaming_response_resume(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.resume(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_resume(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.experimental.automation.with_raw_response.resume(
                "",
            )

    @parametrize
    def test_method_run(self, client: Opencode) -> None:
        automation = client.experimental.automation.run(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_raw_response_run(self, client: Opencode) -> None:
        response = client.experimental.automation.with_raw_response.run(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    def test_streaming_response_run(self, client: Opencode) -> None:
        with client.experimental.automation.with_streaming_response.run(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_run(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.experimental.automation.with_raw_response.run(
                "",
            )


class TestAsyncAutomation:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
            directory="directory",
            expires="expires",
            session_id="sessionID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.create(
            action={
                "prompt": "string",
                "to": {
                    "model": {},
                    "session": "string",
                    "subagent": {},
                },
                "type": "prompt",
            },
            name="name",
            trigger={
                "at": "string",
                "type": "at",
                "tz": "string",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.list()
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.list(
            directory="directory",
            session_id="sessionID",
        )
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationListResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.delete(
            "automationID",
        )
        assert automation is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.delete(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert automation is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.delete(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert automation is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.experimental.automation.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.get(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.get(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.get(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.experimental.automation.with_raw_response.get(
                "",
            )

    @parametrize
    async def test_method_pause(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.pause(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_raw_response_pause(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.pause(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_streaming_response_pause(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.pause(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_pause(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.experimental.automation.with_raw_response.pause(
                "",
            )

    @parametrize
    async def test_method_resume(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.resume(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_raw_response_resume(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.resume(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_streaming_response_resume(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.resume(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_resume(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.experimental.automation.with_raw_response.resume(
                "",
            )

    @parametrize
    async def test_method_run(self, async_client: AsyncOpencode) -> None:
        automation = await async_client.experimental.automation.run(
            "automationID",
        )
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_raw_response_run(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.automation.with_raw_response.run(
            "automationID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationInfo, automation, path=["response"])

    @parametrize
    async def test_streaming_response_run(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.automation.with_streaming_response.run(
            "automationID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationInfo, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_run(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.experimental.automation.with_raw_response.run(
                "",
            )
