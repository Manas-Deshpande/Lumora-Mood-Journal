from datetime import datetime
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Lumora Mood Journal API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MoodEntryCreate(BaseModel):
    mood: str
    note: str

class MoodEntry(MoodEntryCreate):
    id: int
    created_at: str

entries: List[MoodEntry] = []
next_id = 1

@app.get("/api/entries", response_model=List[MoodEntry])
def get_entries():
    return list(reversed(entries))

@app.post("/api/entries", response_model=MoodEntry)
def create_entry(data: MoodEntryCreate):
    global next_id

    entry = MoodEntry(
        id=next_id,
        mood=data.mood,
        note=data.note,
        created_at=datetime.now().strftime("%d %b %Y, %I:%M %p")
    )

    entries.append(entry)
    next_id += 1
    return entry

@app.delete("/api/entries/{entry_id}")
def delete_entry(entry_id: int):
    for entry in entries:
        if entry.id == entry_id:
            entries.remove(entry)
            return {"message": "Entry deleted"}

    raise HTTPException(status_code=404, detail="Entry not found")

@app.get("/")
def root():
    return {"message": "Lumora API is running"}
