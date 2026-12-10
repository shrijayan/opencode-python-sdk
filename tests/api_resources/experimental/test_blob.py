# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from opencode import Opencode, AsyncOpencode
from tests.utils import assert_matches_type
from opencode.pagination import SyncCursorPage, AsyncCursorPage
from opencode.types.shared import BlobInfo

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBlob:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Opencode) -> None:
        blob = client.experimental.blob.create(
            body=b"raw file contents",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Opencode) -> None:
        blob = client.experimental.blob.create(
            body=b"raw file contents",
            name="name",
            session_id="sessionID",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Opencode) -> None:
        response = client.experimental.blob.with_raw_response.create(
            body=b"raw file contents",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = response.parse()
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Opencode) -> None:
        with client.experimental.blob.with_streaming_response.create(
            body=b"raw file contents",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = response.parse()
            assert_matches_type(BlobInfo, blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_update(self, client: Opencode) -> None:
        blob = client.experimental.blob.update(
            blob_id="blobID",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Opencode) -> None:
        blob = client.experimental.blob.update(
            blob_id="blobID",
            metadata={"foo": {}},
            name="name",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Opencode) -> None:
        response = client.experimental.blob.with_raw_response.update(
            blob_id="blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = response.parse()
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Opencode) -> None:
        with client.experimental.blob.with_streaming_response.update(
            blob_id="blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = response.parse()
            assert_matches_type(BlobInfo, blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            client.experimental.blob.with_raw_response.update(
                blob_id="",
            )

    @parametrize
    def test_method_list(self, client: Opencode) -> None:
        blob = client.experimental.blob.list()
        assert_matches_type(SyncCursorPage[BlobInfo], blob, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Opencode) -> None:
        blob = client.experimental.blob.list(
            cursor="cursor",
            limit=0,
            mime="mime",
            session_id="sessionID",
        )
        assert_matches_type(SyncCursorPage[BlobInfo], blob, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Opencode) -> None:
        response = client.experimental.blob.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = response.parse()
        assert_matches_type(SyncCursorPage[BlobInfo], blob, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Opencode) -> None:
        with client.experimental.blob.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = response.parse()
            assert_matches_type(SyncCursorPage[BlobInfo], blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_content(self, client: Opencode) -> None:
        blob = client.experimental.blob.content(
            "blobID",
        )
        assert blob is None

    @parametrize
    def test_raw_response_content(self, client: Opencode) -> None:
        response = client.experimental.blob.with_raw_response.content(
            "blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = response.parse()
        assert blob is None

    @parametrize
    def test_streaming_response_content(self, client: Opencode) -> None:
        with client.experimental.blob.with_streaming_response.content(
            "blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = response.parse()
            assert blob is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_content(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            client.experimental.blob.with_raw_response.content(
                "",
            )

    @parametrize
    def test_method_get(self, client: Opencode) -> None:
        blob = client.experimental.blob.get(
            "blobID",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Opencode) -> None:
        response = client.experimental.blob.with_raw_response.get(
            "blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = response.parse()
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Opencode) -> None:
        with client.experimental.blob.with_streaming_response.get(
            "blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = response.parse()
            assert_matches_type(BlobInfo, blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            client.experimental.blob.with_raw_response.get(
                "",
            )

    @parametrize
    def test_method_remove(self, client: Opencode) -> None:
        blob = client.experimental.blob.remove(
            "blobID",
        )
        assert blob is None

    @parametrize
    def test_raw_response_remove(self, client: Opencode) -> None:
        response = client.experimental.blob.with_raw_response.remove(
            "blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = response.parse()
        assert blob is None

    @parametrize
    def test_streaming_response_remove(self, client: Opencode) -> None:
        with client.experimental.blob.with_streaming_response.remove(
            "blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = response.parse()
            assert blob is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_remove(self, client: Opencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            client.experimental.blob.with_raw_response.remove(
                "",
            )


class TestAsyncBlob:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.create(
            body=b"raw file contents",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.create(
            body=b"raw file contents",
            name="name",
            session_id="sessionID",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.blob.with_raw_response.create(
            body=b"raw file contents",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = await response.parse()
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.blob.with_streaming_response.create(
            body=b"raw file contents",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = await response.parse()
            assert_matches_type(BlobInfo, blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_update(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.update(
            blob_id="blobID",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.update(
            blob_id="blobID",
            metadata={"foo": {}},
            name="name",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.blob.with_raw_response.update(
            blob_id="blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = await response.parse()
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.blob.with_streaming_response.update(
            blob_id="blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = await response.parse()
            assert_matches_type(BlobInfo, blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            await async_client.experimental.blob.with_raw_response.update(
                blob_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.list()
        assert_matches_type(AsyncCursorPage[BlobInfo], blob, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.list(
            cursor="cursor",
            limit=0,
            mime="mime",
            session_id="sessionID",
        )
        assert_matches_type(AsyncCursorPage[BlobInfo], blob, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.blob.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = await response.parse()
        assert_matches_type(AsyncCursorPage[BlobInfo], blob, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.blob.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = await response.parse()
            assert_matches_type(AsyncCursorPage[BlobInfo], blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_content(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.content(
            "blobID",
        )
        assert blob is None

    @parametrize
    async def test_raw_response_content(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.blob.with_raw_response.content(
            "blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = await response.parse()
        assert blob is None

    @parametrize
    async def test_streaming_response_content(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.blob.with_streaming_response.content(
            "blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = await response.parse()
            assert blob is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_content(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            await async_client.experimental.blob.with_raw_response.content(
                "",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.get(
            "blobID",
        )
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.blob.with_raw_response.get(
            "blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = await response.parse()
        assert_matches_type(BlobInfo, blob, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.blob.with_streaming_response.get(
            "blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = await response.parse()
            assert_matches_type(BlobInfo, blob, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            await async_client.experimental.blob.with_raw_response.get(
                "",
            )

    @parametrize
    async def test_method_remove(self, async_client: AsyncOpencode) -> None:
        blob = await async_client.experimental.blob.remove(
            "blobID",
        )
        assert blob is None

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncOpencode) -> None:
        response = await async_client.experimental.blob.with_raw_response.remove(
            "blobID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blob = await response.parse()
        assert blob is None

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncOpencode) -> None:
        async with async_client.experimental.blob.with_streaming_response.remove(
            "blobID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blob = await response.parse()
            assert blob is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_remove(self, async_client: AsyncOpencode) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `blob_id` but received ''"):
            await async_client.experimental.blob.with_raw_response.remove(
                "",
            )
