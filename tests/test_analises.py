"""Testes das análises sobre um conjunto pequeno de vagas com resultado conhecido."""

import pandas as pd
import pytest

from src import analises


def vagas_fixture() -> pd.DataFrame:
    """Seis vagas: 4 júnior de dados, 1 sênior de dados e 1 de DBA (fora da análise)."""
    linhas = [
        # titulo, descricao, modelo, cidade, estado
        ("Analista de Dados Jr", "SQL e Excel", "hybrid", "Rio de Janeiro", "Rio de Janeiro"),
        ("Analista de BI Júnior", "SQL e Power BI", "remote", None, None),
        ("Engenheiro de Dados Jr", "Python e SQL", "on-site", "São Paulo", "São Paulo"),
        ("Analista de Dados Júnior", "Power BI", "hybrid", "Nova Iguaçu", "Rio de Janeiro"),
        ("Cientista de Dados Sênior", "Python", "remote", "São Paulo", "São Paulo"),
        ("Analista de Banco de Dados Jr", "SQL", "on-site", "Recife", "Pernambuco"),
    ]
    df = pd.DataFrame(linhas, columns=["titulo", "descricao", "modelo_trabalho", "cidade", "estado"])
    df["id"] = range(1, len(df) + 1)
    df["tipo"] = "vacancy_type_effective"
    return df


@pytest.fixture
def df() -> pd.DataFrame:
    return analises.preparar(vagas_fixture())


def test_preparar_remove_vagas_de_banco_de_dados(df):
    assert len(df) == 5
    assert "Analista de Banco de Dados Jr" not in df["titulo"].tolist()


def test_skills_junior_vs_geral_calcula_percentual_sobre_cada_base(df):
    tabela = analises.skills_junior_vs_geral(df).set_index("skill")

    # 4 vagas júnior: SQL em 3 (75%); 5 vagas no total: SQL em 3 (60%).
    assert tabela.loc["SQL", "vagas_junior"] == 3
    assert tabela.loc["SQL", "pct_junior"] == pytest.approx(75.0)
    assert tabela.loc["SQL", "pct_geral"] == pytest.approx(60.0)
    # Python: 1 de 4 júnior (25%) e 2 de 5 no total (40%).
    assert tabela.loc["Python", "pct_junior"] == pytest.approx(25.0)
    assert tabela.loc["Python", "pct_geral"] == pytest.approx(40.0)
    assert tabela.index[0] == "SQL"  # ordenado da mais pedida para a menos


def test_por_cargo_nivel_soma_total_por_linha(df):
    tabela = analises.por_cargo_nivel(df)

    assert tabela.loc["Análise de dados", "Júnior"] == 2
    assert tabela.loc["Ciência de dados", "Sênior"] == 1
    assert tabela["Total"].sum() == 5
    assert list(tabela.columns) == ["Júnior", "Sênior", "Total"]


def test_por_modelo_percentual(df):
    tabela = analises.por_modelo(df).set_index("modelo")

    assert tabela.loc["Híbrido", "vagas"] == 2
    assert tabela.loc["Remoto", "pct"] == pytest.approx(40.0)
    assert tabela["pct"].sum() == pytest.approx(100.0)


def test_top_cidades_ignora_vaga_sem_cidade_e_marca_rj(df):
    tabela = analises.top_cidades(df)

    assert tabela.iloc[0]["local"] == "São Paulo/SP"
    assert tabela.iloc[0]["pct"] == pytest.approx(50.0)  # 2 de 4 vagas com cidade
    destaque = dict(zip(tabela["local"], tabela["destaque_rj"]))
    assert destaque == {"São Paulo/SP": False, "Nova Iguaçu/RJ": True, "Rio de Janeiro/RJ": True}


def test_resumo_rj(df):
    rj = analises.resumo_rj(df)

    assert (rj["vagas"], rj["vagas_com_uf"], rj["pct"]) == (2, 4, 50.0)
    assert rj["por_cidade"].to_dict() == {"Rio de Janeiro": 1, "Nova Iguaçu": 1}
