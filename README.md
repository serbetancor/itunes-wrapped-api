
# iTunes Wrapped API 🎵

This is a **custom iTunes Wrapped API** that allows users to access song, artist, album, and genre data.  
Built with **FastAPI**, it is optimized for speed, type safety, and future scalability to **Cloudflare Workers**.

## 📌 Features
- Retrieve lists of songs, artists, albums, and genres.
- Fetch specific items by their unique ID.
- Automatic API documentation generation with FastAPI.
- Optimized for future scalability and cloud deployment.

## 🛠 API Endpoints
- **`GET` /songs** → Get Songs
- **`GET` /songs/{song_id}** → Get Song
- **`GET` /artists** → Get Artists
- **`GET` /artists/{artist_id}** → Get Artist
- **`GET` /albums** → Get Albums
- **`GET` /albums/{album_id}** → Get Album
- **`GET` /genres** → Get Genres
- **`GET` /genres/{genre_id}** → Get Genre
