"""Testes do cliente da Gupy (sem rede: requests.get é substituído por um mock)."""

import json
from unittest.mock import patch

import pytest
import requests

from src import coleta
from src.coleta import ErroAPIGupy, buscar_vagas, parse_vaga, requisitar_com_retry


def item_api(id_vaga: int, **campos) -> dict:
    """Um item no formato devolvido pela API (só com os campos que o projeto usa)."""
    item = {
        "id": id_vaga,
        "name": f"Analista de Dados {id_vaga}",
        "careerPageName": "Empresa X",
        "description": "Requisitos: SQL e Power BI.",
        "type": "vacancy_type_effective",
        "workplaceType": "hybrid",
        "city": "Rio de Janeiro",
        "state": "Rio de Janeiro",
        "publishedDate": "2026-12-22T10:00:00.000Z",
        "applicationDeadline": "2027-01-31T00:00:00.000Z",
        "disabilities": True,
        "jobUrl": f"https://empresa.gupy.io/job/{id_vaga}",
    }
    item.update(campos)
    return item


def resposta_falsa(status: int, corpo: dict | str) -> requests.Response:
    """Cria um requests.Response com status e corpo definidos."""
    resposta = requests.Response()
    resposta.status_code = status
    texto = corpo if isinstance(corpo, str) else json.dumps(corpo)
    resposta._content = texto.encode("utf-8")
    return resposta


def pagina(*ids: int) -> requests.Response:
    return resposta_falsa(200, {"data": [item_api(i) for i in ids],
                                "pagination": {"total": 99, "limit": 2, "offset": 0}})


def test_parse_vaga_renomeia_campos_e_trata_texto_vazio():
    vaga = parse_vaga(item_api(7, city="", state="", name="  Analista de BI  "), "analista de BI")

    assert vaga["id"] == 7
    assert vaga["titulo"] == "Analista de BI"
    assert vaga["cidade"] is None and vaga["estado"] is None  # vaga remota vem com ""
    assert vaga["modelo_trabalho"] == "hybrid"
    assert vaga["pcd"] is True
    assert vaga["termo_busca"] == "analista de BI"


@patch("src.coleta.time.sleep")
@patch("src.coleta.requests.get")
def test_buscar_vagas_percorre_paginas_ate_a_ultima_incompleta(mock_get, _sleep):
    mock_get.side_effect = [pagina(1, 2), pagina(3, 4), pagina(5)]

    vagas = buscar_vagas("analista de dados", por_pagina=2, pausa=0)

    assert [v["id"] for v in vagas] == [1, 2, 3, 4, 5]
    offsets = [c.kwargs["params"]["offset"] for c in mock_get.call_args_list]
    assert offsets == [0, 2, 4]
    assert mock_get.call_args.kwargs["params"]["jobName"] == "analista de dados"


@patch("src.coleta.time.sleep")
@patch("src.coleta.requests.get")
def test_buscar_vagas_para_na_pagina_vazia_sem_confiar_no_total(mock_get, _sleep):
    # O "total" diz 99, mas a segunda página vem vazia: a coleta tem de parar ali.
    mock_get.side_effect = [pagina(1, 2), pagina()]

    vagas = buscar_vagas("cientista de dados", por_pagina=2, pausa=0)

    assert len(vagas) == 2
    assert mock_get.call_count == 2


@patch("src.coleta.time.sleep")
@patch("src.coleta.requests.get")
def test_retry_recupera_apos_falhas_temporarias(mock_get, mock_sleep):
    mock_get.side_effect = [
        requests.ConnectionError("rede caiu"),
        resposta_falsa(429, "Too Many Requests"),
        pagina(1),
    ]

    dados = requisitar_com_retry({"jobName": "x", "limit": 2, "offset": 0})

    assert [item["id"] for item in dados["data"]] == [1]
    assert [c.args[0] for c in mock_sleep.call_args_list] == [5.0, 10.0]  # espera crescente


@patch("src.coleta.time.sleep")
@patch("src.coleta.requests.get")
def test_retry_desiste_depois_das_tentativas(mock_get, _sleep):
    mock_get.return_value = resposta_falsa(503, "Service Unavailable")

    with pytest.raises(ErroAPIGupy, match="3 tentativas"):
        requisitar_com_retry({})
    assert mock_get.call_count == coleta.TENTATIVAS


@patch("src.coleta.requests.get")
def test_erro_definitivo_nao_repete(mock_get):
    mock_get.return_value = resposta_falsa(404, "<html>404 Not Found</html>")

    with pytest.raises(ErroAPIGupy, match="HTTP 404"):
        requisitar_com_retry({})
    assert mock_get.call_count == 1
