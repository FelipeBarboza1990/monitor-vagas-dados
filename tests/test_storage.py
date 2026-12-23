"""Testes do SQLite: deduplicação pelo id da vaga e carga incremental."""

from datetime import datetime

import pytest

from src import main, storage


def vaga(id_vaga: int, termo: str = "analista de dados", **campos) -> dict:
    """Vaga já no formato de src.coleta.parse_vaga."""
    dados = {
        "id": id_vaga, "titulo": f"Vaga {id_vaga}", "empresa": "Empresa X",
        "descricao": "SQL", "tipo": "vacancy_type_effective", "modelo_trabalho": "remote",
        "cidade": None, "estado": None, "publicada_em": "2026-12-20T10:00:00.000Z",
        "prazo_inscricao": None, "pcd": False, "url": None, "termo_busca": termo,
    }
    dados.update(campos)
    return dados


@pytest.fixture
def conexao():
    """Banco em memória, descartado ao fim de cada teste."""
    con = storage.conectar(":memory:")
    yield con
    con.close()


def test_salvar_duas_vezes_nao_duplica(conexao):
    vagas = [vaga(1), vaga(2)]

    assert storage.salvar_vagas(conexao, vagas, "2026-12-23") == 2
    assert storage.salvar_vagas(conexao, vagas, "2026-12-23") == 0
    assert storage.contar_vagas(conexao) == 2


def test_mesma_vaga_em_dois_termos_vira_uma_linha_com_o_primeiro_termo(conexao):
    lote = [vaga(10, "analista de dados"), vaga(10, "analista de BI")]

    assert storage.salvar_vagas(conexao, lote, "2026-12-23") == 1
    (termo,) = conexao.execute("SELECT termo_busca FROM vagas WHERE id = 10").fetchone()
    assert termo == "analista de dados"


def test_nova_coleta_atualiza_vaga_e_preserva_primeira_data(conexao):
    storage.salvar_vagas(conexao, [vaga(5, modelo_trabalho="on-site")], "2026-12-22")
    storage.salvar_vagas(conexao, [vaga(5, modelo_trabalho="hybrid")], "2026-12-23")

    df = storage.carregar_vagas(conexao)
    linha = df.iloc[0]
    assert len(df) == 1
    assert (linha["primeira_coleta"], linha["ultima_coleta"]) == ("2026-12-22", "2026-12-23")
    assert linha["modelo_trabalho"] == "hybrid"


def test_coletar_todos_conta_so_vagas_novas_e_registra_cada_busca(conexao, monkeypatch):
    storage.salvar_vagas(conexao, [vaga(1)], "2026-12-22")  # já existia de ontem
    respostas = {
        "analista de dados": [vaga(1), vaga(2), vaga(3)],
        "engenheiro de dados": [vaga(3, "engenheiro de dados"), vaga(4, "engenheiro de dados")],
    }
    monkeypatch.setattr(main.coleta, "buscar_vagas", lambda termo: respostas[termo])
    monkeypatch.setattr(main.time, "sleep", lambda _: None)

    novas = main.coletar_todos(conexao, datetime(2026, 12, 23, 9, 0, tzinfo=main.FUSO_BRASILIA),
                               termos=list(respostas))

    assert novas == 3  # 2 e 3 pelo primeiro termo, 4 pelo segundo; 1 e 3 repetidas
    assert storage.contar_vagas(conexao) == 4
    resumo = conexao.execute("SELECT termo, recebidas, novas FROM coletas ORDER BY rowid").fetchall()
    assert resumo == [("analista de dados", 3, 2), ("engenheiro de dados", 2, 1)]
    (ultima,) = conexao.execute("SELECT ultima_coleta FROM vagas WHERE id = 1").fetchone()
    assert ultima == "2026-12-23"
