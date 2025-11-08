from __future__ import annotations

import bencodepy

from transmission_resume_parser.models import TorrentResumeData


def parse_bytes(data: bytes) -> TorrentResumeData:
    """Parse Transmission resume data from bytes.

    Args:
        data (bytes): The raw bytes of the Transmission resume file.

    Returns:
        dict: The parsed Transmission resume data.
    """
    bc = bencodepy.Bencode(encoding="utf-8", encoding_fallback="value")
    decoded_data = bc.decode(data)
    return TorrentResumeData.model_validate(decoded_data)
