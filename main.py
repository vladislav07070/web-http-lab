from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
import os
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# Загружаем переменные из файла .env
load_dotenv()

# Получаем строку подключения к Postgres
DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
    return conn

app = FastAPI()

notes = []
next_id = 1


class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=80)
    content: str = Field(..., min_length=1, max_length=500)


@app.get("/")
def home_page():
    return {"message": "do smth"}


@app.get("/hello")
def read_hello():
    return {"message": "Hello from Notes API"}


@app.get("/health")
def return_health():
    return {"status": "ok"}


@app.get("/notes")
def get_notes():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, title, content, created_at, status FROM notes ORDER BY id ASC;")
    notes_list = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return notes_list


@app.post("/notes", status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO notes (user_id, title, content)
        VALUES (%s, %s, %s)
        RETURNING id, title, content, created_at, status;
        """,
        (1, note.title, note.content)
    )
    
    new_note = cursor.fetchone()
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return new_note


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, title, content, created_at, status FROM notes WHERE id = %s;",
        (note_id,)
    )
    note = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
        
    return note

@app.on_event("startup")
def startup():
    try:
        conn = get_db_connection()
        conn.close()
        print(" Успешное подключение к PostgreSQL!")
    except Exception as e:
        print(f" Ошибка подключения к БД: {e}")