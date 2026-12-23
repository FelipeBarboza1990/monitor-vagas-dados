"""Testes das regras de cargo, nível e do dicionário de habilidades."""

import pytest

from src.classificacao import (
    classificar_cargo,
    classificar_nivel,
    extrair_skills,
    normalizar,
    traduzir_modelo,
)


def test_normalizar_tira_acento_maiuscula_e_entidade_html():
    assert normalizar("INGLÊS&nbsp;Avançado &amp; Estatística") == "ingles avancado & estatistica"
    assert normalizar(None) == ""


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("Experiência com SQL Server e Python", ["SQL", "Python"]),
        ("Conhecimento em PowerBI e Power BI Desktop", ["Power BI"]),
        ("Pipelines em PySpark no Databricks", ["Spark", "Databricks"]),
        ("Modelagem no BigQuery (Google Cloud)", ["GCP"]),
        ("Inglês intermediário", ["Inglês"]),
        ("Pacote Office (Excel, VBA)", ["Excel", "VBA"]),
        ("Orquestração com Airflow e transformações em dbt", ["dbt", "Airflow"]),
        ("Processos de ETL/ELT versionados no GitHub", ["ETL", "Git"]),
    ],
)
def test_extrair_skills_reconhece_variacoes(texto, esperado):
    assert extrair_skills(texto) == esperado


@pytest.mark.parametrize(
    "texto",
    [
        "Buscamos excelência operacional",  # "excel" dentro de outra palavra
        "Bancos NoSQL como MongoDB",  # NoSQL não é SQL
        "Trabalho digital com legitimidade",  # "git" dentro de palavras
        "Energia e potência elétrica",  # nada de Power BI
    ],
)
def test_extrair_skills_evita_falsos_positivos(texto):
    assert extrair_skills(texto) == []


def test_extrair_skills_conta_cada_habilidade_uma_vez():
    assert extrair_skills("SQL, SQL avançado e mais SQL") == ["SQL"]


@pytest.mark.parametrize(
    ("titulo", "esperado"),
    [
        ("Analista de Dados Jr.", "Júnior"),
        ("ANALISTA BUSINESS INTELLIGENCE JR", "Júnior"),
        ("Analista de Dados I  - PcD | Grupo X", "Júnior"),
        ("Analista de Dados II", "Pleno"),
        ("Engenheiro de Dados PL/SR", "Pleno"),  # vale o primeiro nível citado
        ("Cientista de Dados Pl.", "Pleno"),
        ("ANALISTA DE DADOS SÊNIOR", "Sênior"),
        ("Analista de BI III - Unidade X", "Sênior"),
        ("CIENTISTA DE DADOS IV", "Sênior"),
        ("Cientista de Dados Especialista", "Especialista/liderança"),
        ("Estagiário(a) em Business Intelligence", "Estágio"),
        ("Analista de Dados (IA)", "Não informado"),
    ],
)
def test_classificar_nivel_pelo_titulo(titulo, esperado):
    assert classificar_nivel(titulo) == esperado


def test_tipo_estagio_da_gupy_prevalece_sobre_o_titulo():
    assert classificar_nivel("Dados e BI", "vacancy_type_internship") == "Estágio"


@pytest.mark.parametrize(
    ("titulo", "esperado"),
    [
        ("Engenheiro(a) de Dados Sênior", "Engenharia de dados"),
        ("Analista Engenharia Dados Sênior", "Engenharia de dados"),
        ("CIENTISTA DE DADOS PL", "Ciência de dados"),
        ("Analista de Business Intelligence Júnior", "BI"),
        ("Analista de Power BI", "BI"),
        ("Hitss | Desenvolvedor Python", "Desenvolvimento Python"),
        ("Analista de Dados Pleno", "Análise de dados"),
        ("Analista de Banco de Dados Sênior", "Outros"),  # DBA é outra carreira
        ("Analista Banco de Dados (DBA) Sr.", "Outros"),
    ],
)
def test_classificar_cargo_pelo_titulo(titulo, esperado):
    assert classificar_cargo(titulo) == esperado


def test_traduzir_modelo():
    assert [traduzir_modelo(m) for m in ["remote", "hybrid", "on-site", None]] == [
        "Remoto", "Híbrido", "Presencial", "Não informado"]
