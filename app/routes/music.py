import json
import os
from datetime import datetime
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import JSONResponse
from app.models.schemas import Track, Artist, Album, Genre, ResponseModel

router = APIRouter()
CURRENT_YEAR = str(datetime.now().year)


def load_data(filename: str):
    """Loads data from a JSON file if it exists."""
    file_path = os.path.join("data", filename)
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    raise HTTPException(status_code=404, detail=f"File {filename} not found")


def remove_none_fields(data):
    """Removes keys with None values from lists and nested dictionaries."""
    if isinstance(data, list):
        return [remove_none_fields(item) for item in data]
    elif isinstance(data, dict):
        return {k: remove_none_fields(v) for k, v in data.items() if v is not None}
    return data


@router.get("/tracks", response_model=ResponseModel[Track])
async def get_tracks(id: int = Query(None), yearly: bool = Query(False)):
    """Gets a list of tracks or a specific track by ID."""
    filename = f"{CURRENT_YEAR}/tracks.json" if yearly else "tracks.json"
    tracks = load_data(filename)

    if id is not None:
        track = next((s for s in tracks["data"] if s["id"] == id), None)
        if not track:
            raise HTTPException(status_code=404, detail="Track not found")
        return JSONResponse(content={"data": [remove_none_fields(track)]})

    return JSONResponse(content={"data": remove_none_fields(tracks["data"])})


@router.get("/artists", response_model=ResponseModel[Artist])
async def get_artists(id: int = Query(None), yearly: bool = Query(False)):
    """Gets a list of artists or a specific artist by ID."""
    filename = f"{CURRENT_YEAR}/artists.json" if yearly else "artists.json"
    artists = load_data(filename)

    if id is not None:
        artist = next((a for a in artists["data"] if a["id"] == id), None)
        if not artist:
            raise HTTPException(status_code=404, detail="Artist not found")
        return JSONResponse(content={"data": [remove_none_fields(artist)]})

    return JSONResponse(content={"data": remove_none_fields(artists["data"])})


@router.get("/albums", response_model=ResponseModel[Album])
async def get_albums(id: int = Query(None), yearly: bool = Query(False)):
    """Gets a list of albums or a specific album by ID."""
    filename = f"{CURRENT_YEAR}/albums.json" if yearly else "albums.json"
    albums = load_data(filename)

    if id is not None:
        album = next((a for a in albums["data"] if a["id"] == id), None)
        if not album:
            raise HTTPException(status_code=404, detail="Album not found")
        return JSONResponse(content={"data": [remove_none_fields(album)]})

    return JSONResponse(content={"data": remove_none_fields(albums["data"])})


@router.get("/genres", response_model=ResponseModel[Genre])
async def get_genres(id: int = Query(None), yearly: bool = Query(False)):
    """Gets a list of genres or a specific genre by ID."""
    filename = f"{CURRENT_YEAR}/genres.json" if yearly else "genres.json"
    genres = load_data(filename)

    if id is not None:
        genre = next((g for g in genres["data"] if g["id"] == id), None)
        if not genre:
            raise HTTPException(status_code=404, detail="Genre not found")
        return JSONResponse(content={"data": [remove_none_fields(genre)]})

    return JSONResponse(content={"data": remove_none_fields(genres["data"])})
