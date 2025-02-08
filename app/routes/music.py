from fastapi import APIRouter, HTTPException
import json
from app.models.schemas import Song, Artist, Album, Genre, ResponseModel

router = APIRouter()


def load_data(filename: str):
    with open(f"data/{filename}", "r", encoding="utf-8") as f:
        return json.load(f)


@router.get("/songs", response_model=ResponseModel[Song])
async def get_songs():
    return load_data("songs.json")


@router.get("/songs/{song_id}", response_model=Song)
async def get_song(song_id: int):
    songs = load_data("songs.json")
    song = next((s for s in songs["data"] if s["id"] == song_id), None)
    if not song:
        raise HTTPException(status_code=404, detail="Song not found")
    return song


@router.get("/artists", response_model=ResponseModel[Artist])
async def get_artists():
    return load_data("artists.json")


@router.get("/artists/{artist_id}", response_model=Artist)
async def get_artist(artist_id: int):
    artists = load_data("artists.json")
    artist = next((a for a in artists["data"] if a["id"] == artist_id), None)
    if not artist:
        raise HTTPException(status_code=404, detail="Artist not found")
    return artist


@router.get("/albums", response_model=ResponseModel[Album])
async def get_albums():
    return load_data("albums.json")


@router.get("/albums/{album_id}", response_model=Album)
async def get_album(album_id: int):
    albums = load_data("albums.json")
    album = next((a for a in albums["data"] if a["id"] == album_id), None)
    if not album:
        raise HTTPException(status_code=404, detail="Album not found")
    return album


@router.get("/genres", response_model=ResponseModel[Genre])
async def get_genres():
    return load_data("genres.json")


@router.get("/genres/{genre_id}", response_model=Genre)
async def get_genre(genre_id: int):
    genres = load_data("genres.json")
    genre = next((g for g in genres["data"] if g["id"] == genre_id), None)
    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    return genre
