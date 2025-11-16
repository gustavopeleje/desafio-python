import sys
import os
import pytest
import json

from httpx import AsyncClient
from httpx import ASGITransport

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app


@pytest.mark.asyncio
async def test_criar_documento_sucesso():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        
        documento_data = {
            "titulo": "Titulo do meu documento",
            "autor": "Autor do documento",
            "conteudo": "Esse é o conteúdo do meu documento. Ele pode conter somente texto, e as informações aqui dentro podem ser extensas...sadasfsada",
            "data": "2025-01-01",
            "latitude": "-30.05968294264794",
            "longitude": "-51.171757376504914"
        }

        response = await ac.post("/documento", json=documento_data)

        assert response.status_code == 200
        assert response.json() == "Documento criado com sucesso!"


@pytest.mark.asyncio
async def test_criar_documento_erro_dados_invalidos():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:

        documento_data_invalido = {
            "titulo": "T",
            "autor": "A",
            "conteudo": "C",
            "data": "data-invalida",
            "latitude": "lat",
            "longitude": "long"
        }

        response = await ac.post("/documento", json=documento_data_invalido)
        assert response.status_code == 422


@pytest.mark.asyncio
async def test_buscar_documento_sem_palavra_chave():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        
        response = await ac.get("/documento")

        assert response.status_code == 422

@pytest.mark.asyncio
async def test_criar_documento_campos_obrigatorios_faltando():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:

        documento_incompleto = {"titulo": "Título Teste"}

        response = await ac.post("/documento", json=documento_incompleto)

        assert response.status_code == 422
