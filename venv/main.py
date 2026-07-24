from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

class Ticket(BaseModel):
    title: str
    priority: Literal["low", "medium", "high"]
    status: str = "open"

tickets_db = []

@app.get("/tickets")
def get_tickets():
    return tickets_db

@app.post("/tickets")
def create_ticket(ticket: Ticket):
    tickets_db.append(ticket)
    return ticket