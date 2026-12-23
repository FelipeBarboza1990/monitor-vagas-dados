"""Cliente da busca pública de vagas da Gupy: paginação, retry e seleção dos campos."""

import logging
import time

import requests

from src.config import MAX_PAGINAS_POR_TERMO, PAUSA_ENTRE_PAGINAS, URL_API, VAGAS_POR_PAGINA

TIMEOUT_SEGUNDOS = 30
TENTATIVAS = 3
ESPERA_INICIAL_SEGUNDOS = 5.0
STATUS_TEMPORARIOS = {429, 500, 502, 503, 504}

# Alguns servidores recusam requisições sem um User-Agent de navegador.
CABECALHOS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    ),
    "Accept": "application/json",
}

logger = logging.getLogger(__name__)


class ErroAPIGupy(Exception):
    """Falha ao consultar a busca de vagas da Gupy."""


def requisitar_com_retry(params: dict) -> dict:
    """Faz o GET com timeout; repete com espera crescente (5s, 10s) em falhas temporárias."""
    for tentativa in range(1, TENTATIVAS + 1):
        try:
            resposta = requests.get(URL_API, params=params, headers=CABECALHOS,
                                    timeout=TIMEOUT_SEGUNDOS)
        except (requests.ConnectionError, requests.Timeout) as erro:
            motivo = f"erro de conexão: {erro}"
        else:
            if resposta.status_code == 200:
                return resposta.json()
            if resposta.status_code not in STATUS_TEMPORARIOS:
                raise ErroAPIGupy(f"HTTP {resposta.status_code}: {resposta.text[:200]}")
            motivo = f"HTTP {resposta.status_code}"

        if tentativa < TENTATIVAS:
            espera = ESPERA_INICIAL_SEGUNDOS * 2 ** (tentativa - 1)
            logger.warning("Tentativa %d/%d falhou (%s). Nova tentativa em %.0fs.",
                           tentativa, TENTATIVAS, motivo, espera)
            time.sleep(espera)

    raise ErroAPIGupy(f"Falha após {TENTATIVAS} tentativas (último erro: {motivo})")


def texto_ou_none(valor: str | None) -> str | None:
    """Tira espaços das pontas; texto vazio vira None (a API manda "" quando não há cidade)."""
    if valor is None:
        return None
    valor = valor.strip()
    return valor or None


def parse_vaga(item: dict, termo: str) -> dict:
    """Seleciona e renomeia os campos de uma vaga da resposta da API."""
    return {
        "id": int(item["id"]),
        "titulo": texto_ou_none(item.get("name")),
        "empresa": texto_ou_none(item.get("careerPageName")),
        "descricao": texto_ou_none(item.get("description")),
        "tipo": texto_ou_none(item.get("type")),
        "modelo_trabalho": texto_ou_none(item.get("workplaceType")),
        "cidade": texto_ou_none(item.get("city")),
        "estado": texto_ou_none(item.get("state")),
        "publicada_em": texto_ou_none(item.get("publishedDate")),
        "prazo_inscricao": texto_ou_none(item.get("applicationDeadline")),
        "pcd": bool(item.get("disabilities")),
        "url": texto_ou_none(item.get("jobUrl")),
        "termo_busca": termo,
    }


def buscar_vagas(termo: str, por_pagina: int = VAGAS_POR_PAGINA,
                 pausa: float = PAUSA_ENTRE_PAGINAS) -> list[dict]:
    """Percorre todas as páginas da busca por `termo` e devolve as vagas já tratadas.

    Para quando uma página vem com menos itens que `por_pagina` (última página). Não usa o
    campo `pagination.total`, porque nos testes ele variou conforme o `limit` pedido.
    """
    vagas = []
    for pagina in range(MAX_PAGINAS_POR_TERMO):
        params = {"jobName": termo, "limit": por_pagina, "offset": pagina * por_pagina}
        itens = requisitar_com_retry(params).get("data", [])
        vagas.extend(parse_vaga(item, termo) for item in itens)
        if len(itens) < por_pagina:
            break
        time.sleep(pausa)
    else:
        logger.warning("'%s': parou no limite de %d páginas", termo, MAX_PAGINAS_POR_TERMO)
    logger.info("'%s': %d vagas recebidas", termo, len(vagas))
    return vagas
