import sqlite3
import uvicorn
from pydantic import BaseModel
from fastapi import FastAPI
from fastapi.responses import FileResponse
#First database, created database
db = "study.db"
class SessionIn(BaseModel):
    subject: str
    date: str
    duration: int
    note: str  = None
def initialize_db():
    conn = sqlite3.connect(db) #to store data from study database
    conn.execute("""                       
                 CREATE TABLE IF NOT EXISTS study_table (
                     id integer primary key autoincrement,
                     subject text not null,
                     date text not null,
                     duration integer not null,
                     note text
                    )
                """)
    conn.commit()
    conn.close()
initialize_db() #calling the defined function
app = FastAPI()

#Now adding feature
@app.post("/entries")
def add_entry(entry: SessionIn):
    conn = sqlite3.connect(db)
    conn.execute("INSERT INTO study_table (subject, date, duration, note) VALUES (?, ?, ?, ?)", (entry.subject, entry.date, entry.duration, entry.note))
    conn.commit()
    conn.close()
    return {"message": "Entry added"}
#Adding done, cuz added new session to db

#Now view feature
@app.get("/entries")
def fetch_dashboard():
    conn = sqlite3.connect(db)
    tb_row = conn.execute("SELECT * FROM study_table").fetchall() #assigned variable name bcuz we had to return value
    conn.close()
    return tb_row
#View done, cuz returned what was in db


#Now editing feature,
@app.put("/entries/{entry_id}")
def edit_entry(entry_id: int, entry: SessionIn):
    conn = sqlite3.connect(db)
    conn.execute('UPDATE study_table set subject = ?, date = ?, duration = ?, note = ? where id = ?', (entry.subject, entry.date, entry.duration, entry.note, entry_id))
    conn.commit()
    conn.close()
    return {"message": "Entry updated"}
#Edit done, cuz UPDATE replace with new session

#Now delete feature
@app.delete("/entries/{entry_id}")
def del_entry(entry_id: int):
    conn = sqlite3.connect(db)
    conn.execute(" DELETE FROM study_table where id = ?", (entry_id,))
    conn.commit()
    conn.close()
    return {"message": "Entry deleted"}
#Deleting entry feature done
@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/script.js")
def script():
    return FileResponse("script.js")

@app.get("/style.css")
def style():
    return FileResponse("style.css")