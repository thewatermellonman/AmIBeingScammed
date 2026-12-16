from fastapi import FastAPI, Form
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi.responses import FileResponse

import sqlite3

error = 0

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

PROJECT_DIR = BASE_DIR.parent

DATA_DIR = PROJECT_DIR / "data"

DB_PATH = DATA_DIR / "submission.db"

def init_db():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slang TEXT NOT NULL,
            example_sentence TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
    connection.commit()
    connection.close()

def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

init_db()

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "form.html")

@app.post("/api/submissions")
async def receive_submission(
    new_slang: str = Form().strip(),
    example_sentence: str = Form().strip()

    if len(new_slang) == 0 and len(example_sentence) == 0:
        error = 3
    else:
        if len(new_slang) == 0:
            error = 2
    elif:
        if len(example_sentence) == 0:
            error = 1
):
    connection = get_db_connection()
    connection.execute(
        """
        INSERT INTO submissions (slang, example_sentence)
        VALUES (?, ?)
        """,
        (new_slang, example_sentence)
    )

    connection.commit()
    connection.close()