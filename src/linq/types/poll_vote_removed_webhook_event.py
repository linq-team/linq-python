# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .shared.chat_handle import ChatHandle
from .webhook_event_type import WebhookEventType

__all__ = ["PollVoteRemovedWebhookEvent", "Data", "DataChat"]


class DataChat(BaseModel):
    """Chat info for poll webhook events."""

    id: str

    is_group: Optional[bool] = None

    owner_handle: Optional[ChatHandle] = None


class Data(BaseModel):
    """Payload for poll.vote.added and poll.vote.removed (one option toggled)."""

    chat: DataChat
    """Chat info for poll webhook events."""

    direction: Literal["inbound", "outbound"]

    message_id: str

    option_id: str

    sender_handle: ChatHandle
    """The voter — always present."""

    service: str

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

    zero_retention: Optional[bool] = None
    """True when this poll is on a zero-day-retention line.

    Votes are unaffected by zero-day-retention — a vote choice is always persisted
    and delivered regardless — this flag is informational only, telling you why this
    poll's other webhooks (poll.sent, poll.updated, etc.) may carry empty option
    text.
    """


class PollVoteRemovedWebhookEvent(BaseModel):
    """Complete webhook payload for poll.vote.removed events"""

    api_version: str
    """API version for the webhook payload format"""

    created_at: datetime
    """When the event was created"""

    data: Data
    """Payload for poll.vote.added and poll.vote.removed (one option toggled)."""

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
