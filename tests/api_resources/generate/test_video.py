# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.types.shared import GenerateVideoJob, GenerateVideoRunning

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVideo:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Opencode) -> None:
        video = client.generate.video.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
        )
        assert_matches_type(GenerateVideoRunning, video, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Opencode) -> None:
        video = client.generate.video.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
            aspect="aspect",
            duration=0,
            end={
                "data": "string",
                "mime": "string",
                "name": "string",
            },
            references=[
                {
                    "data": "string",
                    "mime": "string",
                    "name": "string",
                }
            ],
            resolution="resolution",
            sound=True,
            start={
                "data": "string",
                "mime": "string",
                "name": "string",
            },
        )
        assert_matches_type(GenerateVideoRunning, video, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Opencode) -> None:
        response = client.generate.video.with_raw_response.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video = response.parse()
        assert_matches_type(GenerateVideoRunning, video, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Opencode) -> None:
        with client.generate.video.with_streaming_response.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video = response.parse()
            assert_matches_type(GenerateVideoRunning, video, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get(self, client: Opencode) -> None:
        video = client.generate.video.get(
            "id",
        )
        assert_matches_type(GenerateVideoJob, video, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Opencode) -> None:
        response = client.generate.video.with_raw_response.get(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video = response.parse()
        assert_matches_type(GenerateVideoJob, video, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Opencode) -> None:
        with client.generate.video.with_streaming_response.get(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video = response.parse()
            assert_matches_type(GenerateVideoJob, video, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.generate.video.with_raw_response.get(
                "",
            )


class TestAsyncVideo:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncOpencode) -> None:
        video = await async_client.generate.video.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
        )
        assert_matches_type(GenerateVideoRunning, video, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncOpencode) -> None:
        video = await async_client.generate.video.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
            aspect="aspect",
            duration=0,
            end={
                "data": "string",
                "mime": "string",
                "name": "string",
            },
            references=[
                {
                    "data": "string",
                    "mime": "string",
                    "name": "string",
                }
            ],
            resolution="resolution",
            sound=True,
            start={
                "data": "string",
                "mime": "string",
                "name": "string",
            },
        )
        assert_matches_type(GenerateVideoRunning, video, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncOpencode) -> None:
        response = await async_client.generate.video.with_raw_response.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video = await response.parse()
        assert_matches_type(GenerateVideoRunning, video, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncOpencode) -> None:
        async with async_client.generate.video.with_streaming_response.create(
            model={
                "id": "string",
                "provider_id": "string",
                "variant": "string",
            },
            prompt="prompt",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video = await response.parse()
            assert_matches_type(GenerateVideoRunning, video, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get(self, async_client: AsyncOpencode) -> None:
        video = await async_client.generate.video.get(
            "id",
        )
        assert_matches_type(GenerateVideoJob, video, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncOpencode) -> None:
        response = await async_client.generate.video.with_raw_response.get(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video = await response.parse()
        assert_matches_type(GenerateVideoJob, video, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncOpencode) -> None:
        async with async_client.generate.video.with_streaming_response.get(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video = await response.parse()
            assert_matches_type(GenerateVideoJob, video, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.generate.video.with_raw_response.get(
                "",
            )
