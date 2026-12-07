# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .webhook_event_type import WebhookEventType
from .shared.service_type import ServiceType

__all__ = ["MessageFailedWebhookEvent", "Data"]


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
