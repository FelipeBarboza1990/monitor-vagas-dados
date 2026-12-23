"""Configurações do projeto: fonte, termos de busca e caminhos."""

from pathlib import Path

# Rota pública que o próprio portal de vagas da Gupy (portal.gupy.io) usa para listar
# resultados de busca. Não precisa de login e devolve JSON com a descrição da vaga.
URL_API = "https://portal.gupy.io/api/job-search/jobs"

# Termos pesquisados no campo "nome da vaga". Uma vaga achada por mais de um termo
# é gravada uma vez só (chave primária = id da vaga na Gupy).
TERMOS_BUSCA = [
    "analista de dados",
    "analista de BI",
    "business intelligence",
    "engenheiro de dados",
    "cientista de dados",
    "desenvolvedor python",
]

VAGAS_POR_PAGINA = 50
PAUSA_ENTRE_PAGINAS = 1.5  # segundos entre requisições, para não sobrecarregar o portal
MAX_PAGINAS_POR_TERMO = 40  # trava de segurança: se a API ignorar o offset, o laço termina

RAIZ = Path(__file__).resolve().parent.parent
CAMINHO_BANCO = RAIZ / "data" / "vagas.db"
DIR_DOCS = RAIZ / "docs"
DIR_REPORTS = RAIZ / "reports"

# A API devolve o nome do estado por extenso; para gráficos e tabelas usamos a sigla.
SIGLAS_UF = {
    "Acre": "AC", "Alagoas": "AL", "Amapá": "AP", "Amazonas": "AM", "Bahia": "BA",
    "Ceará": "CE", "Distrito Federal": "DF", "Espírito Santo": "ES", "Goiás": "GO",
    "Maranhão": "MA", "Mato Grosso": "MT", "Mato Grosso do Sul": "MS",
    "Minas Gerais": "MG", "Pará": "PA", "Paraíba": "PB", "Paraná": "PR",
    "Pernambuco": "PE", "Piauí": "PI", "Rio de Janeiro": "RJ",
    "Rio Grande do Norte": "RN", "Rio Grande do Sul": "RS", "Rondônia": "RO",
    "Roraima": "RR", "Santa Catarina": "SC", "São Paulo": "SP", "Sergipe": "SE",
    "Tocantins": "TO",
}
