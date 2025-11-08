from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    WrapSerializer,
)
from pydantic.alias_generators import to_snake

if TYPE_CHECKING:
    from typing_extensions import Annotated, Any


def to_kebab(string: str) -> str:
    """Convert a PascalCase, camelCase, or snake_case string to kebab-case.

    Args:
        string: The string to convert.

    Returns:
        The converted string in snake_case.
    """
    return to_snake(string).replace("_", "-")


def bencode_serializer(
    value: Any, handler: SerializerFunctionWrapHandler, info: SerializationInfo
) -> Any:
    """Custom serializer to convert float to string for bencode compatibility."""
    serialized = handler(value)
    if isinstance(serialized, float) and info.mode == "bencode":
        return str(serialized)
    return serialized


class TorrentResumeProgressData(BaseModel):
    """Model representing the progress data in a Transmission resume file."""

    model_config = ConfigDict(
        alias_generator=to_kebab,
        extra="allow",
    )

    blocks: bytes = Field(default=b"")
    mtimes: list[int] = Field(default_factory=list)
    pieces: bytes = Field(default=b"")


class TorrentResumeSpeedLimitData(BaseModel):
    """Model representing the speed limit data in a Transmission resume file."""

    model_config = ConfigDict(
        alias_generator=to_kebab,
        extra="allow",
    )

    speed_bps: int = Field(default=100000, validation_alias="speed-Bps")
    use_global_speed_limit: int = Field(default=1)
    use_speed_limit: int = Field(default=0)


class TorrentResumeRatioLimitData(BaseModel):
    """Model representing the ratio limit data in a Transmission resume file."""

    model_config = ConfigDict(
        alias_generator=to_kebab,
        extra="allow",
    )

    ratio_limit: Annotated[float, WrapSerializer(bencode_serializer)] = Field(
        default=2.0
    )
    ratio_mode: int = Field(default=0)


class TorrentResumeIdleLimitData(BaseModel):
    """Model representing the idle limit data in a Transmission resume file."""

    model_config = ConfigDict(
        alias_generator=to_kebab,
        extra="allow",
    )

    idle_limit: int = Field(default=30)
    idle_mode: int = Field(default=0)


class TorrentResumeData(BaseModel):
    """Model representing the structure of a Transmission resume file."""

    model_config = ConfigDict(
        alias_generator=to_kebab,
        extra="allow",
    )

    name: str | None = Field(default=None)
    """Name of the torrent"""
    activity_date: int = Field(default=0)
    """Date we last uploaded/downloaded a piece of data"""
    added_date: int = Field(default=0)
    """Date torrent was added"""
    corrupt: int = Field(default=0)
    """Total number of corrupt bytes downloaded"""
    done_date: int = Field(default=0)
    """Date torrent finished downloading"""
    destination: str | None = Field(default=None)
    """Download directory"""
    dnd: list[int] = Field(default_factory=list)
    """Do not download file integer list (one item per file in torrent) 0=download, 1=dnd"""
    downloaded: int = Field(default=0)
    """Total non-corrupt bytes downloaded"""
    uploaded: int = Field(default=0)
    """Total bytes uploaded"""
    incomplete_dir: str | None = Field(default=None)
    """Location of incomplete torrent files"""
    max_peers: int = Field(default=200)
    """Maximum number of connected peers"""
    paused: int = Field(default=0)
    """True if torrent is paused (1=paused, 0=not paused)"""
    peers2: bytes = Field(validation_alias="peers2")
    """IPv4 peers"""
    peers2_6: bytes = Field(validation_alias="peers2-6")
    """IPv6 peers"""
    priority: list[int] = Field(default_factory=list)
    """List of file download priorities (one item per file in torrent), each value is -1 (low), 0 (std), +1 (high)"""
    bandwidth_priority: int = Field(default=0)
    """Torrent bandwidth priority"""
    progress: TorrentResumeProgressData = Field(
        default_factory=TorrentResumeProgressData
    )
    """Torrent progress"""
    speed_limit_up: TorrentResumeSpeedLimitData = Field(
        default_factory=TorrentResumeSpeedLimitData
    )
    """Torrent upload speed limit"""
    speed_limit_down: TorrentResumeSpeedLimitData = Field(
        default_factory=TorrentResumeSpeedLimitData
    )
    """Torrent download speed limit"""
    ratio_limit: TorrentResumeRatioLimitData = Field(
        default_factory=TorrentResumeRatioLimitData
    )
    """Torrent ratio limit"""
    idle_limit: TorrentResumeIdleLimitData = Field(
        default_factory=TorrentResumeIdleLimitData
    )
    """Torrent idle limit"""
    files: list[str] = Field(default_factory=list)
    """List of file paths in the torrent"""
    downloading_time_seconds: int = Field(default=0)
    """Total time spent downloading in seconds"""
    seeding_time_seconds: int = Field(default=0)
    """Total time spent seeding in seconds"""
    group: str | None = Field(default=None)
    """Group name the torrent belongs to"""
    labels: list[str] = Field(default_factory=list)
    """List of labels assigned to the torrent"""
