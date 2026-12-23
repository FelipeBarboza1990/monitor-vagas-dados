"""Gera reports/relatorio.md e os gráficos de docs/ a partir das vagas do banco."""

import logging
from datetime import date
from pathlib import Path

import pandas as pd

from src import analises, graficos
from src.config import DIR_REPORTS

logger = logging.getLogger(__name__)


def formatar_pct(valor: float) -> str:
    """12.5 -> '12,5%'."""
    return f"{valor:.1f}%".replace(".", ",")


def formatar_data(iso: str) -> str:
    """'2026-12-23' -> '23/12/2026'."""
    return date.fromisoformat(iso).strftime("%d/%m/%Y")


def tabela_markdown(df: pd.DataFrame) -> str:
    """Converte um DataFrame pequeno em tabela Markdown (sem depender do pacote tabulate)."""
    colunas = [str(c) for c in df.columns]
    linhas = ["| " + " | ".join(colunas) + " |", "|" + "---|" * len(colunas)]
    for _, linha in df.iterrows():
        linhas.append("| " + " | ".join(str(v) for v in linha) + " |")
    return "\n".join(linhas)


def montar_markdown(vagas: pd.DataFrame, df: pd.DataFrame, hoje: date) -> str:
    """Monta o texto do relatório com os números calculados."""
    ultima = vagas["ultima_coleta"].max()
    ativas = int((df["ultima_coleta"] == ultima).sum())
    cargo_nivel = analises.por_cargo_nivel(df)
    modelo = analises.por_modelo(df)
    cidades = analises.top_cidades(df)
    rj = analises.resumo_rj(df)
    skills = analises.skills_junior_vs_geral(df)
    n_junior = int((df["nivel"] == "Júnior").sum())

    tabela_skills = skills.head(15).assign(
        pct_junior=lambda t: t["pct_junior"].map(formatar_pct),
        pct_geral=lambda t: t["pct_geral"].map(formatar_pct),
    ).rename(columns={
        "skill": "Habilidade", "vagas_junior": "Vagas júnior", "pct_junior": "% júnior",
        "vagas_geral": "Todas as vagas", "pct_geral": "% todas",
    })
    tabela_modelo = modelo.assign(pct=modelo["pct"].map(formatar_pct)).rename(
        columns={"modelo": "Modelo", "vagas": "Vagas", "pct": "%"})
    tabela_cidades = cidades.assign(pct=cidades["pct"].map(formatar_pct))[
        ["local", "vagas", "pct"]].rename(columns={"local": "Cidade", "vagas": "Vagas",
                                                   "pct": "% das vagas com cidade"})
    rj_cidades = ", ".join(f"{cidade} ({qtd})" for cidade, qtd in rj["por_cidade"].items())
    rj_modelos = ", ".join(f"{modelo} ({qtd})" for modelo, qtd in rj["por_modelo"].items())
    niveis = ", ".join(
        f"{nivel} {qtd} ({formatar_pct(analises.percentual(qtd, len(df)))})"
        for nivel, qtd in df["nivel"].value_counts().items())
    junior_modelos = ", ".join(
        f"{modelo} ({qtd})"
        for modelo, qtd in df.loc[df["nivel"] == "Júnior", "modelo"].value_counts().items())

    linhas = [
        "# Relatório de vagas de dados (Gupy)",
        "",
        f"Gerado em {hoje.strftime('%d/%m/%Y')}. Coletas de "
        f"{formatar_data(vagas['primeira_coleta'].min())} a {formatar_data(ultima)}.",
        "",
        f"- Vagas distintas no banco: {len(vagas)}, de {vagas['empresa'].nunique()} "
        "páginas de carreira (empresas)",
        f"- Vagas da área de dados analisadas (sem DBA/banco de dados): {len(df)}",
        f"- Dessas, ainda abertas na última coleta: {ativas}",
        f"- Vagas júnior: {n_junior}",
        "",
        "## Habilidades nas vagas júnior",
        "",
        "![Habilidades nas vagas júnior](../docs/01_skills_junior.png)",
        "",
        tabela_markdown(tabela_skills),
        "",
        "## Vagas por cargo e nível",
        "",
        "![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)",
        "",
        tabela_markdown(cargo_nivel.reset_index().rename(columns={"cargo": "Cargo"})),
        "",
        f"Por nível: {niveis}.",
        "",
        "## Modelo de trabalho",
        "",
        "![Modelo de trabalho](../docs/03_modelo_trabalho.png)",
        "",
        tabela_markdown(tabela_modelo),
        "",
        f"Vagas júnior por modelo: {junior_modelos or '-'}.",
        "",
        "## Cidades e o estado do RJ",
        "",
        "![Cidades com mais vagas](../docs/04_top_cidades.png)",
        "",
        tabela_markdown(tabela_cidades),
        "",
        f"Estado do RJ: {rj['vagas']} de {rj['vagas_com_uf']} vagas com estado informado "
        f"({formatar_pct(rj['pct'])}), {rj['posicao_uf']}º estado no ranking. "
        f"Cidades: {rj_cidades or 'nenhuma'}. Modelo: {rj_modelos or '-'}.",
        "",
        "Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e "
        "habilidades são classificados por regex sobre o título e a descrição "
        "(ver `src/classificacao.py`).",
        "",
    ]
    return "\n".join(linhas)


def gerar_relatorio(vagas: pd.DataFrame, hoje: date, pasta: Path = DIR_REPORTS) -> Path:
    """Gera os quatro gráficos em docs/ e o relatorio.md em reports/."""
    df = analises.preparar(vagas)
    fonte = (f"Fonte: portal de vagas da Gupy, {len(df)} vagas de dados coletadas até "
             f"{formatar_data(vagas['ultima_coleta'].max())}. Elaboração: Felipe Barboza.")
    n_junior = int((df["nivel"] == "Júnior").sum())

    graficos.grafico_skills_junior(analises.skills_junior_vs_geral(df), n_junior, len(df), fonte)
    graficos.grafico_cargo_nivel(analises.por_cargo_nivel(df), fonte)
    graficos.grafico_modelo(analises.por_modelo(df), fonte)
    graficos.grafico_cidades(analises.top_cidades(df), fonte)

    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / "relatorio.md"
    caminho.write_text(montar_markdown(vagas, df, hoje), encoding="utf-8")
    logger.info("Relatório salvo em %s", caminho)
    return caminho
