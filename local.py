from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain_community import HuggingFaceHubEmbedings
from Langchain_Graph import langchain_graph
from flask import flask_app
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Hello, World!"}

@app.get("/graph")
async def get_graph():
    return {"message": "Graph data"}

@app.get("/flask")
async def get_flask():
    return flask_app()
def create_app():
    return app()