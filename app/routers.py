from fastapi import APIRouter, Query, HTTPException
from .models import DocumentoCreate, DocumentoOut
from .service import criar_documento, buscar_por_palavra

router = APIRouter()

@router.post("/documento", response_model=str)
async def criar(doc: DocumentoCreate):
    """
    Cria um novo documento no banco de dados.

    Recebe os dados de um documento no formato JSON, valida o conteúdo e envia para o serviço de persistência.
    Retorna uma mensagem de sucesso caso a operação seja concluída com êxito.

    Args:
        doc (DocumentoCreate): Objeto contendo os campos 'titulo', 'autor', 'conteudo' e 'data' do documento.

    Returns:
        str: Mensagem indicando que o documento foi criado com sucesso.

    Raises:
        HTTPException(500): Em caso de erro interno durante a criação do documento.
    """
    return await criar_documento(doc)

@router.get("/documento", response_model=list[DocumentoOut])
async def buscar(palavraChave: str = Query(...)):
    """
    Busca documentos que contenham a palavra-chave informada.

    Executa uma pesquisa textual no banco de dados utilizando o índice de texto criado previamente.
    Retorna todos os documentos que possuam a palavra informada em seu título, autor ou conteúdo.

    Args:
        palavraChave (str): Palavra usada para filtrar os documentos.

    Returns:
        list[DocumentoOut]: Lista de documentos que contêm a palavra-chave.

    Raises:
        HTTPException(404): Quando nenhum documento é encontrado.
        HTTPException(500): Em caso de erro interno ao buscar os documentos.
    """
    docs = await buscar_por_palavra(palavraChave)
    if not docs:
        raise HTTPException(404, "Nenhum documento encontrado")
    return docs
