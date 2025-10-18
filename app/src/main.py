from fastapi import FastAPI
from app.models.input_model import UserText
from app.models.utils import fetch_intent

app = FastAPI(title="LLM App", version="1.0")

@app.get("/")
def home():
    return {"message" : "Welcome to LLM Intent Classifer. Use /get_intent as POST to get the intent"}
@app.post("/get_intent")
def intent(text : UserText):

    return fetch_intent(dict(text))