# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .supported_content_type import SupportedContentType

__all__ = ["AttachmentCreateParams"]


class AttachmentCreateParams(TypedDict, total=False):
    content_type: Required[SupportedContentType]
    """Supported MIME types for file attachments and media URLs.

    **Images:** image/jpeg, image/png, image/gif, image/heic, image/heif,
    image/tiff, image/bmp, image/svg+xml, image/webp, image/x-icon

    **Videos:** video/mp4, video/quicktime, video/mpeg, video/mpeg2,
    video/x-msvideo, video/3gpp

    **Audio:** audio/mpeg, audio/x-m4a, audio/x-caf, audio/x-wav, audio/x-aiff,
    audio/aac, audio/midi, audio/amr

    **Wallet passes:** application/vnd.apple.pkpass

    **Documents:** application/pdf, text/plain, text/markdown, text/vcard, text/rtf,
    text/csv, text/html, text/calendar, text/xml, application/json,
    application/msword,
    application/vnd.openxmlformats-officedocument.wordprocessingml.document,
    application/vnd.ms-excel,
    application/vnd.openxmlformats-officedocument.spreadsheetml.sheet,
    application/vnd.ms-powerpoint,
    application/vnd.openxmlformats-officedocument.presentationml.presentation,
    application/x-iwork-pages-sffpages, application/x-iwork-numbers-sffnumbers,
    application/x-iwork-keynote-sffkey, application/epub+zip, application/zip,
    application/x-gzip

    **Converted when received:** a Linq iMessage line converts these when it
    receives them. Files you send are delivered as-is. See
    [Receiving Images and Audio](/channel/imessage/api/resources/attachments#receiving-images-and-audio).

    - `audio/x-caf` — converted to `audio/mp4` (M4A).
    - `image/tiff` — converted to `image/jpeg`.

    **Deprecated (accepted but transcoded):**

    - `audio/mp3` — Deprecated. Use `audio/mpeg` instead. Files sent as audio/mp3
      will be delivered as audio/mpeg.
    - `audio/mp4` — Deprecated. Use `audio/x-m4a` instead. Files sent as audio/mp4
      will be delivered as audio/x-m4a.
    - `audio/aiff` — Deprecated. Use `audio/x-aiff` instead. Files sent as
      audio/aiff will be delivered as audio/x-aiff.

    **Unsupported:** FLAC, OGG, and executable files are explicitly rejected.
    """

    filename: Required[str]
    """Name of the file to upload"""

    size_bytes: Required[int]
    """Size of the file in bytes (max 100MB)"""
