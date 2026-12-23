"""Persistência das vagas no SQLite: carga incremental, sem duplicar pelo id da vaga."""

import sqlite3
from pathlib import Path

import pandas as pd

SCHEMA = """
CREATE TABLE IF NOT EXISTS vagas (
    id              INTEGER PRIMARY KEY,  -- id da vaga na Gupy
    titulo          TEXT,
    empresa         TEXT,
    descricao       TEXT,
    tipo            TEXT,     -- vacancy_type_effective, vacancy_type_internship...
    modelo_trabalho TEXT,     -- remote, hybrid, on-site
    cidade          TEXT,
    estado          TEXT,
    publicada_em    TEXT,     -- data ISO informada pela Gupy
    prazo_inscricao TEXT,
    pcd             INTEGER,  -- 1 se a vaga também é aberta para PcD
    url             TEXT,
    termo_busca     TEXT,     -- primeiro termo que encontrou a vaga
    primeira_coleta TEXT NOT NULL,  -- dia em que a vaga apareceu pela primeira vez
    ultima_coleta   TEXT NOT NULL   -- último dia em que a vaga ainda estava na busca
);

CREATE TABLE IF NOT EXISTS coletas (
    data_hora  TEXT NOT NULL,
    termo      TEXT NOT NULL,
    recebidas  INTEGER NOT NULL,
    novas      INTEGER NOT NULL
);
"""

# Vaga nova entra inteira; vaga já conhecida só atualiza os campos que podem mudar
# e a data da última coleta. primeira_coleta e termo_busca ficam como estavam.
UPSERT = """
INSERT INTO vagas (id, titulo, empresa, descricao, tipo, modelo_trabalho, cidade, estado,
                   publicada_em, prazo_inscricao, pcd, url, termo_busca,
                   primeira_coleta, ultima_coleta)
VALUES (:id, :titulo, :empresa, :descricao, :tipo, :modelo_trabalho, :cidade, :estado,
        :publicada_em, :prazo_inscricao, :pcd, :url, :termo_busca,
        :data_coleta, :data_coleta)
ON CONFLICT (id) DO UPDATE SET
    titulo = excluded.titulo,
    descricao = excluded.descricao,
    modelo_trabalho = excluded.modelo_trabalho,
    cidade = excluded.cidade,
    estado = excluded.estado,
    prazo_inscricao = excluded.prazo_inscricao,
    ultima_coleta = excluded.ultima_coleta
"""


def conectar(caminho: Path | str) -> sqlite3.Connection:
    """Abre (ou cria) o banco e garante que as tabelas existam."""
    if caminho != ":memory:":
        Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    conexao = sqlite3.connect(caminho)
    conexao.executescript(SCHEMA)
    return conexao


def contar_vagas(conexao: sqlite3.Connection) -> int:
    """Quantidade de vagas distintas no banco."""
    (total,) = conexao.execute("SELECT COUNT(*) FROM vagas").fetchone()
    return total


def salvar_vagas(conexao: sqlite3.Connection, vagas: list[dict], data_coleta: str) -> int:
    """Grava as vagas com upsert e retorna quantas vagas novas entraram no banco."""
    antes = contar_vagas(conexao)
    linhas = [{**vaga, "data_coleta": data_coleta} for vaga in vagas]
    with conexao:  # transação: confirma tudo ou nada
        conexao.executemany(UPSERT, linhas)
    return contar_vagas(conexao) - antes


def registrar_coleta(conexao: sqlite3.Connection, data_hora: str, termo: str,
                     recebidas: int, novas: int) -> None:
    """Guarda um resumo de cada busca (útil para acompanhar a automação)."""
    with conexao:
        conexao.execute("INSERT INTO coletas VALUES (?, ?, ?, ?)",
                        (data_hora, termo, recebidas, novas))


def carregar_vagas(conexao: sqlite3.Connection) -> pd.DataFrame:
    """Lê todas as vagas do banco como DataFrame."""
    return pd.read_sql_query("SELECT * FROM vagas ORDER BY id", conexao)
