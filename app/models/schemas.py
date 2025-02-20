from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Generic, TypeVar

T = TypeVar("T")


class ResponseModel(BaseModel, Generic[T]):
    data: List[T]


class Track(BaseModel):
    id: int
    name: str
    duration: int
    trackNumber: int
    artist: str
    album: str
    albumArtist: Optional[str] = None
    year: int
    genre: str
    playCount: int
    timePlayed: int
    positionsGained: Optional[int] = None
    position: int
    image: str


class Artist(BaseModel):
    id: int
    name: str
    tracks: List[Track]
    tracksCount: int
    timePlayed: int
    positionsGained: Optional[int] = None
    position: int
    image: str


class Album(BaseModel):
    id: int
    name: str
    artist: Optional[str] = None
    year: int
    genre: str
    playCount: int
    timePlayed: int
    tracks: List[Track]
    positionsGained: Optional[int] = None
    position: int
    image: Optional[str] = None


class Genre(BaseModel):
    id: int
    name: str
    albums: List[Album]
    artists: List[str]
    timePlayed: int
    positionsGained: Optional[int] = None
    position: int
