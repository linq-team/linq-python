# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["PollCreateParams", "Poll", "PollOption"]


class PollCreateParams(TypedDict, total=False):
    poll: Required[Poll]
    """Poll content to create.

    A poll needs at least two options. Options are add-only and immutable — there is
    no title/question (send that as a normal text message).
    """


class PollOption(TypedDict, total=False):
    text: Required[str]


class Poll(TypedDict, total=False):
    """Poll content to create.

    A poll needs at least two options. Options are add-only and
    immutable — there is no title/question (send that as a normal text message).
    """

    options: Required[Iterable[PollOption]]

    idempotency_key: str
    """Supported for backward compatibility.

    Use the `Idempotency-Key` header in new code. If both are set, this key is used.

    A repeat with the same key returns the first poll and does not send it again.
    """
