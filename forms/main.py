from fastapi import FastAPI, Form
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi import HTTPException

import sqlite3

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

PROJECT_DIR = BASE_DIR.parent

DATA_DIR = PROJECT_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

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
    new_slang: str = Form(),
    example_sentence: str = Form(),

):

    connection = None

    try:
        new_slang = new_slang.strip()
        example_sentence = example_sentence.strip()

        if len(new_slang) == 0 or len(example_sentence) == 0:
            raise HTTPException(status_code=400, detail="empty field")

        if len(new_slang) > 100:
            raise HTTPException(status_code=422, detail="slang has too many characters")

        if len(example_sentence) > 500:
            raise HTTPException(status_code=422, detail="example sentence has too many characters")
        
        connection = get_db_connection()
        connection.execute(
            """
            INSERT INTO submissions (slang, example_sentence)
            VALUES (?, ?)
            """,
            (new_slang, example_sentence)
        )

        connection.commit()

        response = {
                    "new_slang": new_slang,
                    "example_sentence": example_sentence,
                    "message": "Submission success"
                }
        return response

    except sqlite3.Error as e:
        print(f"Error occured: {e}")
        if connection is not None:
            connection.rollback()
            raise HTTPException(status_code=500, detail="server error")
        else:
            raise HTTPException(status_code=500, detail="connection failed")
    finally:
        if connection:
            connection.close()