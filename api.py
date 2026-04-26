from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from modelo import predecir
from respuestas import respuestas

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/chat")
def chat(pregunta: str):
    categoria = predecir(pregunta)
    respuesta = respuestas.get(categoria, "No tengo una respuesta para eso.")

    return {
        "pregunta": pregunta,
        "categoria": categoria,
        "respuesta": respuesta
    }