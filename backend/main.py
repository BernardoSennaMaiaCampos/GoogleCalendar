from fastapi import FastAPI
from calendar_service import criar_evento

app = FastAPI()

@app.post("/confirmar")

def confirmar_inscricao():

    link = criar_evento()

    return {
        "mensagem": "Inscrição confirmada",
        "evento_calendar": link
    }