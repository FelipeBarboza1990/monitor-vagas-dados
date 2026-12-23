"""Gráficos PNG salvos em docs/ (API orientada a objetos do Matplotlib: não abre janela)."""

import logging
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

from src.config import DIR_DOCS

COR_PRINCIPAL = "#1f4e79"
COR_SECUNDARIA = "#9fb8d1"
COR_DESTAQUE = "#c0392b"
CORES_NIVEIS = {
    "Estágio": "#d6e4f0",
    "Júnior": "#c0392b",
    "Pleno": "#7fa7cf",
    "Sênior": "#1f4e79",
    "Especialista/liderança": "#0b2540",
    "Não informado": "#bdbdbd",
}

logger = logging.getLogger(__name__)


def salvar(figura: Figure, nome: str, fonte: str, pasta: Path = DIR_DOCS) -> Path:
    """Escreve a fonte no rodapé e salva o PNG."""
    figura.text(0.01, 0.01, fonte, fontsize=8, color="#555555")
    figura.tight_layout(rect=(0, 0.04, 1, 1))
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / f"{nome}.png"
    figura.savefig(caminho, dpi=130)
    logger.info("Gráfico salvo: %s", caminho.name)
    return caminho


def limpar_eixo(eixo) -> None:
    """Remove bordas de cima e da direita."""
    eixo.spines[["top", "right"]].set_visible(False)


def grafico_skills_junior(tabela: pd.DataFrame, n_junior: int, n_geral: int,
                          fonte: str, top: int = 12) -> Path:
    """Barras horizontais: % das vagas júnior que pedem cada habilidade, contra todas as vagas."""
    dados = tabela.head(top).iloc[::-1]  # inverte para a mais pedida ficar no topo
    posicoes = range(len(dados))
    figura = Figure(figsize=(10, 6.5))
    eixo = figura.subplots()
    eixo.barh([p + 0.2 for p in posicoes], dados["pct_junior"], height=0.4,
              color=COR_DESTAQUE, label=f"Vagas júnior ({n_junior})")
    eixo.barh([p - 0.2 for p in posicoes], dados["pct_geral"], height=0.4,
              color=COR_SECUNDARIA, label=f"Todas as vagas de dados ({n_geral})")
    for p, valor in zip(posicoes, dados["pct_junior"]):
        eixo.text(valor + 1, p + 0.2, f"{valor:.0f}%", va="center", fontsize=9)
    eixo.set_yticks(list(posicoes), dados["skill"])
    eixo.set_xlim(0, 105)
    eixo.set_xlabel("% das vagas que citam a habilidade no título ou na descrição")
    eixo.set_title("Habilidades mais pedidas nas vagas júnior de dados", loc="left", fontsize=13)
    eixo.legend(loc="lower right", frameon=False)
    limpar_eixo(eixo)
    return salvar(figura, "01_skills_junior", fonte)


def grafico_cargo_nivel(tabela: pd.DataFrame, fonte: str) -> Path:
    """Barras empilhadas: vagas por cargo, divididas por nível."""
    dados = tabela.drop(columns="Total").iloc[::-1]
    figura = Figure(figsize=(10, 5.5))
    eixo = figura.subplots()
    acumulado = pd.Series(0, index=dados.index)
    for nivel in dados.columns:
        eixo.barh(dados.index, dados[nivel], left=acumulado, color=CORES_NIVEIS[nivel],
                  label=nivel)
        acumulado += dados[nivel]
    for posicao, total in enumerate(acumulado):
        eixo.text(total + 1, posicao, str(total), va="center", fontsize=9)
    eixo.set_xlabel("Vagas")
    eixo.set_title("Vagas de dados por cargo e nível", loc="left", fontsize=13)
    eixo.legend(loc="lower right", frameon=False, fontsize=9)
    limpar_eixo(eixo)
    return salvar(figura, "02_vagas_cargo_nivel", fonte)


def grafico_modelo(tabela: pd.DataFrame, fonte: str) -> Path:
    """Barras verticais: remoto, híbrido e presencial, com quantidade e percentual."""
    figura = Figure(figsize=(8, 5))
    eixo = figura.subplots()
    barras = eixo.bar(tabela["modelo"], tabela["vagas"], color=COR_PRINCIPAL)
    for barra, vagas, pct in zip(barras, tabela["vagas"], tabela["pct"]):
        eixo.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 1,
                  f"{vagas} ({pct:.1f}%)".replace(".", ","), ha="center", fontsize=10)
    eixo.set_ylabel("Vagas")
    eixo.set_title("Modelo de trabalho das vagas de dados", loc="left", fontsize=13)
    limpar_eixo(eixo)
    return salvar(figura, "03_modelo_trabalho", fonte)


def grafico_cidades(tabela: pd.DataFrame, fonte: str) -> Path:
    """Barras horizontais das cidades com mais vagas; cidades do RJ em destaque."""
    dados = tabela.iloc[::-1]
    cores = [COR_DESTAQUE if rj else COR_PRINCIPAL for rj in dados["destaque_rj"]]
    figura = Figure(figsize=(10, 5.5))
    eixo = figura.subplots()
    eixo.barh(dados["local"], dados["vagas"], color=cores)
    for posicao, vagas in enumerate(dados["vagas"]):
        eixo.text(vagas + 0.5, posicao, str(vagas), va="center", fontsize=9)
    eixo.set_xlabel("Vagas (só as que informam cidade; remotas costumam vir sem)")
    eixo.set_title("Cidades com mais vagas de dados (em vermelho: estado do RJ)",
                   loc="left", fontsize=13)
    limpar_eixo(eixo)
    return salvar(figura, "04_top_cidades", fonte)
