from __future__ import annotations

import bencodepy

from transmission_resume_parser.models import TorrentResumeData


def encode_model(data: TorrentResumeData) -> bytes:
    """Encode Transmission resume data to bytes.

    Args:
        data (TorrentResumeData): The Transmission resume data to encode.

    Returns:
        bytes: The encoded Transmission resume data as bytes.
    """
    bc = bencodepy.Bencode(encoding="utf-8", encoding_fallback="value")
    dict_data = data.model_dump(
        mode="bencode", by_alias=True, exclude_none=True
    )
    encoded_data = bc.encode(dict_data)
    return encoded_data
