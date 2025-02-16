from fastapi import APIRouter, HTTPException, Query
import json
from app.models.schemas import Track, Artist, Album, Genre, ResponseModel

router = APIRouter()


def load_data(filename: str):
    with open(f"data/{filename}", "r", encoding="utf-8") as f:
        return json.load(f)


@router.get("/tracks", response_model=ResponseModel[Track])
async def get_tracks(id: int = Query(None)):
    tracks = load_data("tracks.json")
    if id is not None:
        track = next((s for s in tracks["data"] if s["id"] == id), None)
        if not track:
            raise HTTPException(status_code=404, detail="track not found")
        return track
    return tracks


@router.get("/artists", response_model=ResponseModel[Artist])
async def get_artists(id: int = Query(None)):
    artists = load_data("artists.json")
    if id is not None:
        artist = next((a for a in artists["data"] if a["id"] == id), None)
        if not artist:
            raise HTTPException(status_code=404, detail="Artist not found")
        return {"data": [artist]}
    return artists


@router.get("/albums", response_model=ResponseModel[Album])
async def get_albums(album_id: int = Query(None)):
    albums = load_data("albums.json")
    if album_id is not None:
        album = next((a for a in albums["data"] if a["id"] == album_id), None)
        if not album:
            raise HTTPException(status_code=404, detail="Album not found")
        return album
    return albums


@router.get("/genres", response_model=ResponseModel[Genre])
async def get_genres(genre_id: int = Query(None)):
    genres = load_data("genres.json")
    if genre_id is not None:
        genre = next((g for g in genres["data"] if g["id"] == genre_id), None)
        if not genre:
            raise HTTPException(status_code=404, detail="Genre not found")
        return genre
    return genres
