from .db import collection
from bson import ObjectId
import logging
from datetime import datetime

async def criar_documento(data):
    """
    Insere um novo documento na coleção do MongoDB.

    Converte o campo 'data' para o formato datetime antes de salvar, garantindo compatibilidade com o MongoDB.
    Caso ocorra algum erro durante a inserção, registra no log e levanta uma exceção.

    Args:
        data (Documento): Objeto Pydantic contendo as informações do documento (título, autor, conteúdo e data).

    Returns:
        str: Mensagem de sucesso indicando que o documento foi criado.

    Raises:
        Exception: Em caso de falha na inserção do documento no banco de dados.
    """
    try:
        doc = data.dict()
        
        if isinstance(doc.get("data"), datetime) is False:
            doc["data"] = datetime.combine(doc["data"], datetime.min.time())

        await collection.insert_one(doc)

        return "Documento criado com sucesso!"
    
    except Exception as e:
        logging.error(f"Erro ao tentar criar documento no banco de dados: {e}")
        raise Exception("Erro ao tentar criar documento no banco de dados") from e


async def buscar_por_palavra(chave: str):
    """
    Busca documentos no MongoDB que contenham a palavra-chave informada.

    Realiza a consulta usando índice de texto ($text) para garantir melhor desempenho e relevância dos resultados.
    Em caso de falha na consulta, registra no log e levanta uma exceção.

    Args:
        chave (str): Palavra-chave usada na busca textual.

    Returns:
        list[dict]: Lista de documentos que contêm a palavra-chave, 
                    cada um com os campos 'titulo', 'autor', 'conteudo' e 'data'.

    Raises:
        Exception: Em caso de erro na busca de documentos no banco de dados.
    """
    try:
        cursor = collection.find({"$text": {"$search": chave}})
    except Exception as e:
        logging.error(f"Erro ao tentar buscar documento no banco de dados: {e}")
        raise Exception("Erro ao tentar buscar documento no banco de dados") from e
    
    docs = []
    try:
        async for d in cursor:
            docs.append({
                "titulo": d["titulo"],
                "autor": d["autor"],
                "conteudo": d["conteudo"],
                "data": d["data"]
            })
    except Exception as e:
        logging.error(f"Erro ao tentar criar a estrutura de retorno do documento: {e}")
        raise Exception("Erro ao tentar criar a estrutura de retorno do documento") from e
        
    return docs