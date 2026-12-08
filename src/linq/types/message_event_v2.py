# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel
from .shared.chat_handle import ChatHandle
from .shared.service_type import ServiceType
from .schemas_message_effect import SchemasMessageEffect
from .schemas_text_part_response import SchemasTextPartResponse
from .schemas_media_part_response import SchemasMediaPartResponse

__all__ = [
    "MessageEventV2",
    "Chat",
    "ChatHealthStatus",
    "Part",
    "PartSchemasLinkPartResponse",
    "PartSchemasIMessageAppPartResponse",
    "PartSchemasIMessageAppPartResponseApp",
    "PartSchemasIMessageAppPartResponseLayout",
    "PartSchemasAppClipPartResponse",
    "ReplyTo",
]


class ChatHealthStatus(BaseModel):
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


class Chat(BaseModel):
    """Chat information"""

    id: str
    """Chat identifier"""

    health_status: ChatHealthStatus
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
    """Your phone number's handle. Always has is_me=true."""


class PartSchemasLinkPartResponse(BaseModel):
    """A rich link preview part"""

    type: Literal["link"]
    """Indicates this is a rich link preview part"""

    value: str
    """The URL"""


class PartSchemasIMessageAppPartResponseApp(BaseModel):
    """Identifies the iMessage app (Messages app extension) that backs the card."""

    bundle_id: str
    """Bundle identifier of the Messages app extension."""

    name: str
    """Display name of the app."""

    team_id: str
    """The app's 10-character team identifier."""

    app_store_id: Optional[int] = None
    """The owning app's App Store id, when known."""


class PartSchemasIMessageAppPartResponseLayout(BaseModel):
    """Visible layout of the card."""

    caption: Optional[str] = None
    """Primary label, top-left and bold."""

    subcaption: Optional[str] = None
    """Secondary label, below caption on the left."""

    trailing_caption: Optional[str] = None
    """Label shown top-right."""

    trailing_subcaption: Optional[str] = None
    """Label shown below trailing_caption."""


class PartSchemasIMessageAppPartResponse(BaseModel):
    """An iMessage app card part."""

    app: PartSchemasIMessageAppPartResponseApp
    """Identifies the iMessage app (Messages app extension) that backs the card."""

    layout: PartSchemasIMessageAppPartResponseLayout
    """Visible layout of the card."""

    type: Literal["imessage_app"]
    """Indicates this is an iMessage app card part."""

    url: str
    """The URL the recipient's app opens when the user taps the card."""

    fallback_text: Optional[str] = None
    """Fallback text for surfaces that cannot render the card."""


class PartSchemasAppClipPartResponse(BaseModel):
    """An Apple Pay App Clip payment card part"""

    type: Literal["app_clip"]
    """Indicates this is an App Clip payment card part"""

    value: str
    """The checkout link the card opens"""

    description: Optional[str] = None
    """The card's summary line, composed by Linq from the checkout session"""

    image_url: Optional[str] = None
    """The card's preview image"""

    title: Optional[str] = None
    """The card's headline, composed by Linq from the checkout session"""


Part: TypeAlias = Annotated[
    Union[
        SchemasTextPartResponse,
        SchemasMediaPartResponse,
        PartSchemasLinkPartResponse,
        PartSchemasIMessageAppPartResponse,
        PartSchemasAppClipPartResponse,
    ],
    PropertyInfo(discriminator="type"),
]


class ReplyTo(BaseModel):
    """Reference to the message this is replying to (for threaded replies)"""

    message_id: Optional[str] = None
    """ID of the message being replied to"""

    part_index: Optional[int] = None
    """Index of the part being replied to"""


class MessageEventV2(BaseModel):
    """Unified payload for message webhooks when using `webhook_version: "2026-02-03"`.

    This schema is used for message.sent, message.received, message.delivered, and message.read
    events when the subscription URL includes `?version=2026-02-03`.

    Key differences from V1 (2025-01-01):
    - `direction`: "inbound" or "outbound" instead of `is_from_me` boolean
    - `sender_handle`: Full handle object for the sender
    - `chat`: Nested object with `id`, `is_group`, and `owner_handle`
    - Message fields (`id`, `parts`, `effect`, etc.) are at the top level, not nested in `message`

    Timestamps indicate the message state:
    - `message.sent`: sent_at set, delivered_at=null, read_at=null
    - `message.received`: sent_at set, delivered_at=null, read_at=null
    - `message.delivered`: sent_at set, delivered_at set, read_at=null
    - `message.read`: sent_at set, delivered_at set, read_at set
    """

    id: str
    """Message identifier"""

    chat: Chat
    """Chat information"""

    direction: Literal["inbound", "outbound"]
    """Message direction - "outbound" if sent by you, "inbound" if received"""

    parts: List[Part]
    """Message parts (text and/or media)"""

    sender_handle: ChatHandle
    """The handle that sent this message"""

    service: ServiceType
    """Messaging service type.

    Where this names the transport a message used, it is per-message: a chat's own
    `service` can differ from a message in it, and Apple can downgrade an individual
    message.
    """

    delivered_at: Optional[datetime] = None
    """When the message was delivered. Null if not yet delivered."""

    device_first_seen_at: Optional[datetime] = None
    """
    When the sending device was first seen for this sender (this item's time for a
    newly seen device). Absent for SMS/RCS, for items from your own line, and when
    the device could not be identified.
    """

    device_id: Optional[str] = None
    """
    An opaque identifier for the sending device, stable per device and the same
    across messages, edits, reactions and poll votes from it. Pair it with
    `device_status` to tell a sender's devices apart, including after a new device
    has become `known`. Absent for SMS/RCS, for items from your own line, and when
    the device could not be identified.
    """

    device_status: Optional[Literal["first_contact", "known", "new"]] = None
    """The device a sender used, relative to devices we've seen from them before.

    `first_contact` = their first device (first message we've seen from this
    sender); `known` = a device we've seen before; `new` = a device we have NOT seen
    for a sender who already had one (the account/SIM-takeover signal).
    """

    effect: Optional[SchemasMessageEffect] = None
    """iMessage effect applied to a message (screen or bubble animation)"""

    idempotency_key: Optional[str] = None
    """Idempotency key for deduplication of outbound messages."""

    preferred_service: Optional[Literal["iMessage", "SMS", "RCS", "auto"]] = None
    """Preferred messaging service type.

    Includes "auto" for default fallback behavior.
    """

    read_at: Optional[datetime] = None
    """When the message was read. Null if not yet read."""

    reconciled_at: Optional[datetime] = None
    """
    Present only when this message was recovered by reconciliation rather than
    delivered live, and set to the time of that recovery. The field is omitted
    entirely for normally-delivered messages, which is the overwhelming majority.
    When present, expect `sent_at` to be substantially earlier than delivery of this
    event: the message is genuine but is arriving late and out of real-time order,
    so treat it as history rather than as a live inbound (for example, suppress
    auto-replies).
    """

    reply_to: Optional[ReplyTo] = None
    """Reference to the message this is replying to (for threaded replies)"""

    sent_at: Optional[datetime] = None
    """When the message was sent. Null if not yet sent."""

    subject: Optional[str] = None
    """Subject line of the message, shown in bold above the text.

    Null if none. Only iMessage and MMS support a subject. RCS does not: a subject
    sent over RCS arrives merged into the text as its first line.
    """

    zero_retention: Optional[bool] = None
    """True when this message was sent on a zero-day-retention line.

    `parts` is always empty in that case — Linq never persists this message's
    content, so there is nothing to include here, not even a count or type of what
    was sent.
    """
