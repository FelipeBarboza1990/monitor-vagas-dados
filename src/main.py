"""Ponto de entrada: coleta as vagas de todos os termos e gera o relatório.

Uso:
    python -m src.main              # coleta na Gupy e refaz relatório e gráficos
    python -m src.main --sem-coleta # só refaz relatório e gráficos com o banco atual
"""

import argparse
import logging
import sqlite3
import time
from datetime import datetime, timedelta, timezone

from src import coleta, storage
from src.config import CAMINHO_BANCO, PAUSA_ENTRE_PAGINAS, TERMOS_BUSCA
from src.relatorio import gerar_relatorio

# Horário de Brasília (UTC-3, sem horário de verão desde 2019). O runner do GitHub usa UTC.
FUSO_BRASILIA = timezone(timedelta(hours=-3))

logger = logging.getLogger(__name__)


def coletar_todos(conexao: sqlite3.Connection, agora: datetime,
                  termos: list[str] = TERMOS_BUSCA) -> int:
    """Busca cada termo e grava no banco. Retorna o total de vagas novas."""
    data_coleta = agora.date().isoformat()
    total_novas = 0
    for termo in termos:
        vagas = coleta.buscar_vagas(termo)
        novas = storage.salvar_vagas(conexao, vagas, data_coleta)
        storage.registrar_coleta(conexao, agora.isoformat(timespec="seconds"), termo,
                                 len(vagas), novas)
        logger.info("'%s': %d novas no banco", termo, novas)
        total_novas += novas
        time.sleep(PAUSA_ENTRE_PAGINAS)
    logger.info("Coleta concluída: %d vagas novas, %d no total",
                total_novas, storage.contar_vagas(conexao))
    return total_novas


def main() -> None:
    """Executa a coleta (opcional) e gera relatório e gráficos."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--sem-coleta", action="store_true",
                        help="não acessa a Gupy; usa o que já está em data/vagas.db")
    argumentos = parser.parse_args()

    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    agora = datetime.now(FUSO_BRASILIA)
    conexao = storage.conectar(CAMINHO_BANCO)
    try:
        if argumentos.sem_coleta:
            logger.info("Coleta pulada (--sem-coleta)")
        else:
            coletar_todos(conexao, agora)
        gerar_relatorio(storage.carregar_vagas(conexao), agora.date())
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
