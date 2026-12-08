import asyncio
import os
import httpx
from dotenv import load_dotenv

from banner import exibir_boas_vindas
from history import add_message, create_session, get_session

load_dotenv()

url = os.getenv("OLLAMA_URL")

def recebe_mensagem():
    mensagem = input("")
    return mensagem

def formata_payload(session, message, role):
    payload = {
        "model" : "qwen2.5:1.5b",
        "messages" : add_message(session, message, role),
        "stream" : False
    }
    return payload

def formata_resposta(resposta: dict):
    return resposta.get("response")

async def manda_req_modelo(payload):
    response = {}
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url=url, json=payload, timeout=20.0)
            data = response.json()
            return {"message" : data, "status_code": response.status_code}
        except httpx.HTTPStatusError as e:
            return {"message" : e.response.text, "status_code": e.response.status_code}

async def main():
    exibir_boas_vindas()
    session = None
    while True:
        mensagem = recebe_mensagem()
        if session is None:
            session_id = create_session(mensagem)
            session = get_session(session_id)

        payload = formata_payload(session, mensagem, role="user")
        message = await manda_req_modelo(payload)
        print(message)


if __name__ == "__main__":
    asyncio.run(main())