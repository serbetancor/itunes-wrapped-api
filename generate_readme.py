import requests
import json

API_URL = "http://127.0.0.1:8000/openapi.json"
README_FILE = "README.md"

GENERAL_DESCRIPTION = """
# iTunes Wrapped API 🎵

This is a **custom iTunes Wrapped API** that allows users to access song, artist, album, and genre data.  
Built with **FastAPI**, it is optimized for speed, type safety, and future scalability to **Cloudflare Workers**.

## 📌 Features
- Retrieve lists of songs, artists, albums, and genres.
- Fetch specific items by their unique ID.
- Automatic API documentation generation with FastAPI.
- Optimized for future scalability and cloud deployment.

## 🛠 API Endpoints
"""


def fetch_openapi():
    """Fetch the OpenAPI schema from the running API."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching OpenAPI schema: {e}")
        return None


def generate_readme(openapi_data):
    """Generate README.md based on OpenAPI documentation."""
    if not openapi_data:
        return

    readme_content = GENERAL_DESCRIPTION

    for path, methods in openapi_data.get("paths", {}).items():
        for method, details in methods.items():
            summary = details.get("summary", "No description available")
            readme_content += f"- **`{method.upper()}` {path}** → {summary}\n"

    with open(README_FILE, "w", encoding="utf-8") as f:
        f.write(readme_content)


if __name__ == "__main__":
    openapi_data = fetch_openapi()
    generate_readme(openapi_data)
