# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types import SkillListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSkill:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        skill = client.skill.list()
        assert_matches_type(SkillListResponse, skill, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Opencode) -> None:
        skill = client.skill.list(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(SkillListResponse, skill, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.skill.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        skill = response.parse()
        assert_matches_type(SkillListResponse, skill, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.skill.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            skill = response.parse()
            assert_matches_type(SkillListResponse, skill, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_file(self, client: Opencode) -> None:
        skill = client.skill.file(
            path="path",
            skill_id="skillID",
        )
        assert skill is None

    @parametrize
    def test_method_file_with_all_params(self, client: Opencode) -> None:
        skill = client.skill.file(
            path="path",
            skill_id="skillID",
            location={
                "directory": "string",
            },
        )
        assert skill is None

    @parametrize
    def test_raw_response_file(self, client: Opencode) -> None:
        response = client.skill.with_raw_response.file(
            path="path",
            skill_id="skillID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        skill = response.parse()
        assert skill is None

    @parametrize
    def test_streaming_response_file(self, client: Opencode) -> None:
        with client.skill.with_streaming_response.file(
            path="path",
            skill_id="skillID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            skill = response.parse()
            assert skill is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_file(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `skill_id` but received ''"):
            client.skill.with_raw_response.file(
                path="path",
                skill_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path` but received ''"):
            client.skill.with_raw_response.file(
                path="",
                skill_id="skillID",
            )


class TestAsyncSkill:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        skill = await async_client.skill.list()
        assert_matches_type(SkillListResponse, skill, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncOpencode) -> None:
        skill = await async_client.skill.list(
            location={
                "directory": "string",
            },
        )
        assert_matches_type(SkillListResponse, skill, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.skill.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        skill = await response.parse()
        assert_matches_type(SkillListResponse, skill, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.skill.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            skill = await response.parse()
            assert_matches_type(SkillListResponse, skill, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_file(self, async_client: AsyncOpencode) -> None:
        skill = await async_client.skill.file(
            path="path",
            skill_id="skillID",
        )
        assert skill is None

    @parametrize
    async def test_method_file_with_all_params(self, async_client: AsyncOpencode) -> None:
        skill = await async_client.skill.file(
            path="path",
            skill_id="skillID",
            location={
                "directory": "string",
            },
        )
        assert skill is None

    @parametrize
    async def test_raw_response_file(self, async_client: AsyncOpencode) -> None:
        response = await async_client.skill.with_raw_response.file(
            path="path",
            skill_id="skillID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        skill = await response.parse()
        assert skill is None

    @parametrize
    async def test_streaming_response_file(self, async_client: AsyncOpencode) -> None:
        async with async_client.skill.with_streaming_response.file(
            path="path",
            skill_id="skillID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            skill = await response.parse()
            assert skill is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_file(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `skill_id` but received ''"):
            await async_client.skill.with_raw_response.file(
                path="path",
                skill_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path` but received ''"):
            await async_client.skill.with_raw_response.file(
                path="",
                skill_id="skillID",
            )
