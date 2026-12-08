# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from linq import LinqAPIV3, AsyncLinqAPIV3
from linq.types import Message
from tests.utils import assert_matches_type
from linq.pagination import SyncListMessagesPagination, AsyncListMessagesPagination
from linq.types.chats import MessageSendResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMessages:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: LinqAPIV3) -> None:
        message = client.chats.messages.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
        )
        assert_matches_type(SyncListMessagesPagination[Message], message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: LinqAPIV3) -> None:
        message = client.chats.messages.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(SyncListMessagesPagination[Message], message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: LinqAPIV3) -> None:
        response = client.chats.messages.with_raw_response.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        message = response.parse()
        assert_matches_type(SyncListMessagesPagination[Message], message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: LinqAPIV3) -> None:
        with client.chats.messages.with_streaming_response.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            message = response.parse()
            assert_matches_type(SyncListMessagesPagination[Message], message, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: LinqAPIV3) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chats.messages.with_raw_response.list(
                chat_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send(self, client: LinqAPIV3) -> None:
        message = client.chats.messages.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={},
        )
        assert_matches_type(MessageSendResponse, message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_with_all_params(self, client: LinqAPIV3) -> None:
        message = client.chats.messages.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={
                "effect": {
                    "name": "confetti",
                    "type": "screen",
                },
                "experience": {
                    "action": "attach_card",
                    "name": "agentcard",
                    "params": {"foo": "bar"},
                },
                "idempotency_key": "msg-abc123xyz",
                "parts": [
                    {
                        "type": "text",
                        "value": "Hello, world!",
                        "inline_stickers": [
                            {
                                "range": [15, 17],
                                "attachment_id": "550e8400-e29b-41d4-a716-446655440000",
                                "url": "https://cdn.linqapp.com/attachments/partners/acme/550e8400-e29b-41d4-a716-446655440000/sticker.png",
                            },
                            {
                                "range": [19, 21],
                                "attachment_id": "7c9e6679-7425-40de-944b-e07fc1f90ae7",
                                "url": "https://cdn.linqapp.com/attachments/partners/acme/550e8400-e29b-41d4-a716-446655440000/sticker.png",
                            },
                        ],
                        "mention": "+14155551234",
                        "mention_range": [4, 9],
                        "text_decorations": [
                            {
                                "range": [0, 5],
                                "animation": "shake",
                                "style": "bold",
                            },
                            {
                                "range": [6, 11],
                                "animation": "shake",
                                "style": "bold",
                            },
                        ],
                    }
                ],
                "preferred_service": "iMessage",
                "reply_to": {
                    "message_id": "550e8400-e29b-41d4-a716-446655440000",
                    "part_index": 0,
                },
                "subject": "Your order has shipped",
            },
            force_notify=False,
            override_optout=False,
        )
        assert_matches_type(MessageSendResponse, message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_send(self, client: LinqAPIV3) -> None:
        response = client.chats.messages.with_raw_response.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        message = response.parse()
        assert_matches_type(MessageSendResponse, message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_send(self, client: LinqAPIV3) -> None:
        with client.chats.messages.with_streaming_response.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            message = response.parse()
            assert_matches_type(MessageSendResponse, message, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_send(self, client: LinqAPIV3) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chats.messages.with_raw_response.send(
                chat_id="",
                message={},
            )


class TestAsyncMessages:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLinqAPIV3) -> None:
        message = await async_client.chats.messages.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
        )
        assert_matches_type(AsyncListMessagesPagination[Message], message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLinqAPIV3) -> None:
        message = await async_client.chats.messages.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(AsyncListMessagesPagination[Message], message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLinqAPIV3) -> None:
        response = await async_client.chats.messages.with_raw_response.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        message = await response.parse()
        assert_matches_type(AsyncListMessagesPagination[Message], message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLinqAPIV3) -> None:
        async with async_client.chats.messages.with_streaming_response.list(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            message = await response.parse()
            assert_matches_type(AsyncListMessagesPagination[Message], message, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncLinqAPIV3) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chats.messages.with_raw_response.list(
                chat_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send(self, async_client: AsyncLinqAPIV3) -> None:
        message = await async_client.chats.messages.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={},
        )
        assert_matches_type(MessageSendResponse, message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_with_all_params(self, async_client: AsyncLinqAPIV3) -> None:
        message = await async_client.chats.messages.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={
                "effect": {
                    "name": "confetti",
                    "type": "screen",
                },
                "experience": {
                    "action": "attach_card",
                    "name": "agentcard",
                    "params": {"foo": "bar"},
                },
                "idempotency_key": "msg-abc123xyz",
                "parts": [
                    {
                        "type": "text",
                        "value": "Hello, world!",
                        "inline_stickers": [
                            {
                                "range": [15, 17],
                                "attachment_id": "550e8400-e29b-41d4-a716-446655440000",
                                "url": "https://cdn.linqapp.com/attachments/partners/acme/550e8400-e29b-41d4-a716-446655440000/sticker.png",
                            },
                            {
                                "range": [19, 21],
                                "attachment_id": "7c9e6679-7425-40de-944b-e07fc1f90ae7",
                                "url": "https://cdn.linqapp.com/attachments/partners/acme/550e8400-e29b-41d4-a716-446655440000/sticker.png",
                            },
                        ],
                        "mention": "+14155551234",
                        "mention_range": [4, 9],
                        "text_decorations": [
                            {
                                "range": [0, 5],
                                "animation": "shake",
                                "style": "bold",
                            },
                            {
                                "range": [6, 11],
                                "animation": "shake",
                                "style": "bold",
                            },
                        ],
                    }
                ],
                "preferred_service": "iMessage",
                "reply_to": {
                    "message_id": "550e8400-e29b-41d4-a716-446655440000",
                    "part_index": 0,
                },
                "subject": "Your order has shipped",
            },
            force_notify=False,
            override_optout=False,
        )
        assert_matches_type(MessageSendResponse, message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_send(self, async_client: AsyncLinqAPIV3) -> None:
        response = await async_client.chats.messages.with_raw_response.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        message = await response.parse()
        assert_matches_type(MessageSendResponse, message, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_send(self, async_client: AsyncLinqAPIV3) -> None:
        async with async_client.chats.messages.with_streaming_response.send(
            chat_id="550e8400-e29b-41d4-a716-446655440000",
            message={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            message = await response.parse()
            assert_matches_type(MessageSendResponse, message, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_send(self, async_client: AsyncLinqAPIV3) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chats.messages.with_raw_response.send(
                chat_id="",
                message={},
            )
