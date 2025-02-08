from pydantic import BaseModel
from typing import List, Optional


class Song(BaseModel):
    id: int
    title: str
    artist_id: int
    album_id: int
    genre_id: int
    duration: int


class Artist(BaseModel):
    id: int
    name: str


class Album(BaseModel):
    id: int
    title: str
    artist_id: int
    year: int


class Genre(BaseModel):
    id: int
    name: str
