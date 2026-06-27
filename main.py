from fastapi import FastAPI
import sqlite3

app = FastAPI(title="Terminbuchung API")


# Test route
@app.get("/")
def home():
    return {"message": "Система бронирования терминов активна!"}