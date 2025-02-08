from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import music
import threading
import time
import subprocess
import uvicorn

app = FastAPI(
    title="iTunes API",
    description="Custom iTunes Wrapped API",
    version="1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(music.router)


def update_readme():
    time.sleep(2)
    subprocess.run(["python", "generate_readme.py"], check=False)


if __name__ == "__main__":
    threading.Thread(target=update_readme, daemon=True).start()
    uvicorn.run(app, host="127.0.0.1", port=8000)
