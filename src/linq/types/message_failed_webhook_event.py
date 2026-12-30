# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .shared.chat_handle import ChatHandle
from .webhook_event_type import WebhookEventType
from .shared.service_type import ServiceType

__all__ = ["MessageFailedWebhookEvent", "Data", "DataChat", "DataChatHealthStatus"]


class DataChatHealthStatus(BaseModel):
    """**[BETA]** Current health for a chat.

    Always present — chats start at `HEALTHY` and may shift based on engagement and delivery signals on the conversation. Many `AT_RISK` or `CRITICAL` chats on a single line increase the risk of line flagging.

    Switch on `status` to surface chat and line health in your UI — the enum is the long-term contract. Each status carries a `doc_url` that deep-links to the relevant section of the Chat Health guide. To gate a send, act on the response rather than the status: a `403` is the authoritative answer.

    See the [Chat Health guide](/channel/imessage/guides/chats/chat-health) for what each status means and how to react.
    """

    doc_url: str
    """Deep-link to the relevant section of the Chat Health guide for this status."""

    status: Literal["HEALTHY", "AT_RISK", "CRITICAL", "OPTED_OUT"]
    """Current health bucket for the chat.

    See the [Chat Health guide](/channel/imessage/guides/chats/chat-health) for what
    each value means and how to react. `doc_url` deep-links to the relevant section.

    `OPTED_OUT` — the recipient sent `STOP`, `UNSUBSCRIBE`, `OPTOUT`, `CANCEL`,
    `END`, or `QUIT`. The keyword must be the whole trimmed message, never part of a
    longer one: `STOP` counts, `please stop` does not. Most keywords must match
    exactly, including case. `OPT OUT` is the exception — it matches in any casing,
    with or without the space or a hyphen, so `opt out`, `Opt-Out` and `optout` all
    count. It clears as soon as they reply again: any later message from them that
    is not itself an opt-out keyword opts them back in immediately — a reply in any
    conversation with you counts, the same way the block does.

    `OPTED_OUT` marks only the conversation the keyword arrived in. The block below
    is wider than the mark, so a conversation still reading `HEALTHY` can be blocked
    as well — gate on the `403`, not on the status. Group threads are never marked
    and are never blocked.

    Linq enforces this: while a recipient is opted out, every send to them is
    rejected with `403` (error code `2024`) before the message is queued, across
    every chat and every line on your account. Nothing is delivered, including a
    final courtesy message — to send one, set `override_optout: true` on that single
    request.
    """

    updated_at: datetime
    """When this status last changed."""


class DataChat(BaseModel):
    """
    The chat the failed message belongs to, in the same shape as `chat` on the other message webhooks.
    `is_group` and `health_status` are absent when the chat could not be loaded.
    """

    id: Optional[str] = None
    """Chat identifier"""

    health_status: Optional[DataChatHealthStatus] = None
    """**[BETA]** Current health for a chat.

    Always present — chats start at `HEALTHY` and may shift based on engagement and
    delivery signals on the conversation. Many `AT_RISK` or `CRITICAL` chats on a
    single line increase the risk of line flagging.

    Switch on `status` to surface chat and line health in your UI — the enum is the
    long-term contract. Each status carries a `doc_url` that deep-links to the
    relevant section of the Chat Health guide. To gate a send, act on the response
    rather than the status: a `403` is the authoritative answer.

    See the [Chat Health guide](/channel/imessage/guides/chats/chat-health) for what
    each status means and how to react.
    """

    is_group: Optional[bool] = None
    """Whether this is a group chat"""

    owner_handle: Optional[ChatHandle] = None
    """Your phone number's handle, i.e.

    the line the message failed on. Always has is_me=true.
    """


class Data(BaseModel):
    """
    Error details for message.failed webhook events.
    See [WebhookErrorCode](#/components/schemas/WebhookErrorCode) for the full error code reference.

    This event can follow `message.sent`. In rare cases the message can still be delivered after this event fires — a `message.delivered` webhook for the same message ID may follow.
    """

    code: int
    """Error codes in webhook failure events.

    The possible set varies by event: message.failed and poll.failed can carry 3007,
    4001, 4002, 4005, 4007, or 4008 (4006 is deprecated and no longer sent); the
    group update failure events (chat.group_name_update_failed,
    chat.group_icon_update_failed) carry 3007 or 4001; chat.background_update_failed
    carries 1005, 2011, 4001, or 5002.
    """

    failed_at: datetime
    """When the failure was detected"""

    chat: Optional[DataChat] = None
    """
    The chat the failed message belongs to, in the same shape as `chat` on the other
    message webhooks. `is_group` and `health_status` are absent when the chat could
    not be loaded.
    """

    chat_id: Optional[str] = None
    """Chat identifier (UUID)"""

    detail_code: Optional[int] = None
    """
    Opaque diagnostic code identifying the specific failure class within `code`.
    Values are not enumerated and may change without notice — log it and include it
    in support requests, but do not branch on it.
    """

    message_id: Optional[str] = None
    """Message identifier (UUID)"""

    preferred_service: Optional[Literal["iMessage", "SMS", "RCS", "auto"]] = None
    """Preferred messaging service type.

    Includes "auto" for default fallback behavior.
    """

    reason: Optional[str] = None
    """Human-readable description of the failure"""

    service: Optional[ServiceType] = None
    """Messaging service type.

    Where this names the transport a message used, it is per-message: a chat's own
    `service` can differ from a message in it, and Apple can downgrade an individual
    message.
    """


class MessageFailedWebhookEvent(BaseModel):
    """Complete webhook payload for message.failed events"""

    api_version: str
    """API version for the webhook payload format"""

    created_at: datetime
    """When the event was created"""

    data: Data
    """
    Error details for message.failed webhook events. See
    [WebhookErrorCode](#/components/schemas/WebhookErrorCode) for the full error
    code reference.

    This event can follow `message.sent`. In rare cases the message can still be
    delivered after this event fires — a `message.delivered` webhook for the same
    message ID may follow.
    """

    event_id: str
    """Unique identifier for this event (for deduplication)"""

    event_type: WebhookEventType
    """Valid webhook event types that can be subscribed to.

    **Note:** `message.edited` is only delivered to subscriptions using
    `webhook_version: "2026-02-03"`. Subscribing to this event on a v2025
    subscription will not produce any deliveries.
    """

    partner_id: str
    """Partner identifier. Present on all webhooks for cross-referencing."""

    trace_id: str
    """Trace ID for debugging and correlation across systems."""

    webhook_version: str
    """
    Date-based webhook payload version. Determined by the `?version=` query
    parameter in your webhook subscription URL. If no version parameter is
    specified, defaults based on subscription creation date.
    """
