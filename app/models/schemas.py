from pydantic import BaseModel
from typing import List, Optional, Generic, TypeVar

T = TypeVar("T")


class ResponseModel(BaseModel, Generic[T]):
    data: List[T]


class Song(BaseModel):
    id: int
    name: str
    duration: int
    trackNumber: int
    artist: str
    album: str
    albumArtist: str
    year: int
    genre: str
    playCount: int
    timePlayed: int
    positionsGained: int
    position: int
    image: str


class Artist(BaseModel):
    id: int
    name: str
    songs: List[Song]
    songsCount: int
    timePlayed: int
    positionsGained: int
    position: int
    image: str


class Album(BaseModel):
    id: int
    name: str
    artist: str
    year: int
    genre: str
    playCount: int
    timePlayed: int
    tracks: List[Song]
    positionsGained: int
    position: int
    image: Optional[str] = None


class Genre(BaseModel):
    id: int
    name: str
    albums: List[Album]
    artists: List[str]
    timePlayed: int
    positionsGained: int
    position: int
