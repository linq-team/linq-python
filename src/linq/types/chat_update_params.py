# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["ChatUpdateParams"]


class ChatUpdateParams(TypedDict, total=False):
    display_name: str
    """New display name for the chat (group chats only)"""

    group_chat_icon: str
    """
    URL of an image to set as the group chat icon (group chats only). Send an empty
    string (`""`) to remove the current icon. The removal is confirmed by a
    `chat.group_icon_updated` webhook with a null `new_value`.
    """
