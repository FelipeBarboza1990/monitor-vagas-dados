"""Análises das vagas: cargo x nível, modelo de trabalho, cidades e habilidades pedidas."""

import pandas as pd

from src.classificacao import ORDEM_NIVEIS, SKILLS, enriquecer
from src.config import SIGLAS_UF

UF_DESTAQUE = "RJ"


def percentual(parte: int, total: int) -> float:
    """Percentual com 1 casa; 0 quando não há base."""
    return round(parte / total * 100, 1) if total else 0.0


def preparar(vagas: pd.DataFrame) -> pd.DataFrame:
    """Classifica as vagas, tira as que não são da área de dados e monta UF e 'Cidade/UF'."""
    df = enriquecer(vagas)
    df = df[df["cargo"] != "Outros"].copy()
    df["uf"] = df["estado"].map(SIGLAS_UF)
    df["local"] = df["cidade"] + "/" + df["uf"]  # fica nulo quando a vaga não informa cidade
    return df


def por_cargo_nivel(df: pd.DataFrame) -> pd.DataFrame:
    """Tabela cargo x nível com totais, níveis na ordem estágio -> especialista."""
    tabela = pd.crosstab(df["cargo"], df["nivel"])
    tabela = tabela.reindex(columns=[n for n in ORDEM_NIVEIS if n in tabela.columns])
    tabela["Total"] = tabela.sum(axis=1)
    return tabela.sort_values("Total", ascending=False)


def por_modelo(df: pd.DataFrame) -> pd.DataFrame:
    """Quantidade e percentual de vagas remotas, híbridas e presenciais."""
    contagem = df["modelo"].value_counts()
    return pd.DataFrame({
        "modelo": contagem.index,
        "vagas": contagem.values,
        "pct": [percentual(v, len(df)) for v in contagem.values],
    })


def top_cidades(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """As `n` cidades com mais vagas; o percentual é sobre as vagas que informam cidade."""
    com_cidade = df.dropna(subset=["local"])
    contagem = com_cidade.groupby(["local", "uf"]).size().rename("vagas").reset_index()
    contagem = contagem.sort_values(["vagas", "local"], ascending=[False, True]).head(n)
    contagem["pct"] = [percentual(v, len(com_cidade)) for v in contagem["vagas"]]
    contagem["destaque_rj"] = contagem["uf"] == UF_DESTAQUE
    return contagem.reset_index(drop=True)


def resumo_rj(df: pd.DataFrame) -> dict:
    """Números do estado do RJ: total, participação e quebra por cidade e modelo."""
    com_uf = df.dropna(subset=["uf"])
    rj = com_uf[com_uf["uf"] == UF_DESTAQUE]
    ranking_ufs = com_uf["uf"].value_counts()
    return {
        "vagas": len(rj),
        "vagas_com_uf": len(com_uf),
        "pct": percentual(len(rj), len(com_uf)),
        "posicao_uf": int(ranking_ufs.index.get_loc(UF_DESTAQUE)) + 1 if len(rj) else None,
        "por_cidade": rj["cidade"].value_counts(),
        "por_modelo": rj["modelo"].value_counts(),
    }


def frequencia_skills(df: pd.DataFrame) -> pd.DataFrame:
    """Em quantas vagas (e em que % delas) cada habilidade aparece, da mais pedida à menos."""
    vagas = df[list(SKILLS)].sum().astype(int)
    tabela = pd.DataFrame({"skill": vagas.index, "vagas": vagas.values})
    tabela["pct"] = [percentual(v, len(df)) for v in tabela["vagas"]]
    return tabela.sort_values(["vagas", "skill"], ascending=[False, True]).reset_index(drop=True)


def skills_junior_vs_geral(df: pd.DataFrame) -> pd.DataFrame:
    """Frequência das habilidades nas vagas júnior lado a lado com todas as vagas de dados."""
    junior = frequencia_skills(df[df["nivel"] == "Júnior"])
    geral = frequencia_skills(df)
    return junior.merge(geral, on="skill", suffixes=("_junior", "_geral"))
