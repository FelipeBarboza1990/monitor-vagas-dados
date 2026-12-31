# Monitor de Vagas de Dados (Gupy)

[![Testes](https://github.com/FelipeBarboza1990/monitor-vagas-dados/actions/workflows/tests.yml/badge.svg)](https://github.com/FelipeBarboza1990/monitor-vagas-dados/actions/workflows/tests.yml)

Coleta automática e diária de vagas públicas de dados (analista de dados, BI, engenharia e ciência de dados, desenvolvimento Python) no portal de vagas da Gupy. As vagas ficam em um banco SQLite incremental, sem duplicar pelo id da vaga, e um dicionário de expressões regulares mede quais habilidades as empresas pedem, com foco nas vagas júnior.

[![Coleta diária](https://github.com/FelipeBarboza1990/monitor-vagas-dados/actions/workflows/coleta_diaria.yml/badge.svg)](https://github.com/FelipeBarboza1990/monitor-vagas-dados/actions/workflows/coleta_diaria.yml)

**Problema.** Quem procura a primeira vaga em dados lê dezenas de anúncios e fica sem saber o que realmente pesa: SQL ou Python? Power BI ou Tableau? Tem vaga remota para júnior? Cada anúncio é texto livre, com títulos escritos de jeitos diferentes ("Analista de Dados Jr.", "ANALISTA DE DADOS I", "Pessoa Analista de Dados - Jr"). Este projeto junta as vagas em um banco, padroniza cargo, nível e modelo de trabalho e conta as habilidades citadas, com números que se atualizam sozinhos todo dia.

![Habilidades mais pedidas nas vagas júnior de dados](docs/01_skills_junior.png)

## Stack

- Python 3.12: requests (API), pandas (análises), matplotlib (gráficos), `re` e `unicodedata` (classificação por regex)
- SQLite com upsert (`INSERT ... ON CONFLICT DO UPDATE`) para a carga incremental
- pytest (53 testes, sem acesso à rede)
- GitHub Actions para a coleta diária

## Fonte dos dados

| Dado | Origem | Link exato |
|---|---|---|
| Vagas publicadas (título, descrição, empresa, cidade, estado, modelo de trabalho, tipo de contrato, data de publicação) | Portal de vagas da Gupy, busca pública | https://portal.gupy.io/api/job-search/jobs?jobName=analista%20de%20dados&limit=50&offset=0 |
| Página de busca equivalente, para conferir no navegador | Portal de vagas da Gupy | https://portal.gupy.io/job-search/term=analista%20de%20dados |

Data da primeira coleta: 23/12/2026. Termos pesquisados: "analista de dados", "analista de BI", "business intelligence", "engenheiro de dados", "cientista de dados" e "desenvolvedor python" (lista em `src/config.py`).

**Sobre a rota usada.** O endereço `portal.api.gupy.io/api/v1/jobs`, citado em vários tutoriais, devolveu 404 nos testes de 23/12/2026. A rota `portal.gupy.io/api/job-search/jobs` é a que o próprio portal chama quando alguém pesquisa uma vaga: é pública, não exige login e devolve JSON com a descrição completa. O projeto não abre páginas de candidatura nem nada que precise de conta. Entre uma página e outra da busca há uma pausa de 1,5 s, e falhas temporárias (429, 5xx) são repetidas com espera crescente (5 s, 10 s).

**O que a coleta guarda** (tabela `vagas` em `data/vagas.db`): id da vaga na Gupy (chave primária), título, empresa, descrição, tipo de vaga, modelo de trabalho, cidade, estado, datas de publicação e de prazo, se é aberta a PcD, link, termo que achou a vaga e as datas da primeira e da última coleta em que a vaga apareceu. A tabela `coletas` guarda quantas vagas cada termo devolveu e quantas eram novas em cada execução.

## Arquitetura

```mermaid
flowchart LR
    A[Portal Gupy<br>busca pública] -->|JSON paginado| B[coleta.py<br>paginação, pausa, retry]
    B --> C[storage.py<br>upsert pelo id]
    C --> D[(data/vagas.db)]
    D --> E[classificacao.py<br>cargo, nível, modelo,<br>skills por regex]
    E --> F[analises.py<br>pandas]
    F --> G[relatorio.py]
    G --> H[reports/relatorio.md]
    G --> I[docs/*.png]
    J[GitHub Actions<br>todo dia 08:00] -->|python -m src.main| B
```

Fluxo de uma execução (`python -m src.main`):

1. Para cada termo, pede as páginas de 50 vagas até vir uma página incompleta. O campo `pagination.total` da API não é usado porque nos testes ele mudava conforme o `limit` pedido (100 com `limit=50`, 138 com `limit=10`, para a mesma busca).
2. Grava com upsert: vaga nova entra inteira; vaga já conhecida (achada por outro termo ou em outro dia) só atualiza título, descrição, local, prazo e a data da última coleta.
3. Lê o banco com pandas, classifica e gera o relatório e os quatro gráficos.

**Classificação** (`src/classificacao.py`). O texto é normalizado (minúsculas, sem acento, entidades HTML como `&nbsp;` decodificadas) e passa por listas de regras em ordem, valendo a primeira que bater:

- **Cargo**, pelo título: Engenharia de dados, Ciência de dados, BI, Desenvolvimento Python, Análise de dados. Vagas de banco de dados/DBA saem da análise (8 vagas), porque são outra carreira e entravam na busca só pela palavra "dados".
- **Nível**, pelo título: Estágio, Júnior (`jr`, `júnior`, `I`, recém-formados), Pleno (`pl`, `pleno`, `II`), Sênior (`sr`, `sênior`, `III`, `IV`), Especialista/liderança. Vaga sem nível no título fica como "Não informado". Vaga cadastrada na Gupy como estágio conta como Estágio.
- **Habilidades**, no título + descrição: 22 itens (SQL, Python, Excel, Power BI, Tableau, Looker, Qlik, Spark, Databricks, AWS, Azure, GCP, dbt, Airflow, ETL, Git, Docker, Pandas, VBA, Estatística, Machine Learning, Inglês). Cada regex usa `\b` para não contar "excelência" como Excel nem "NoSQL" como SQL; os testes cobrem esses casos.

## Resultados (coleta de 23/12/2026)

Os números abaixo saem do código rodando sobre o banco: os de cada seção estão em [`reports/relatorio.md`](reports/relatorio.md), e os da deduplicação, na tabela `coletas`.

- **Volume:** 256 vagas distintas no banco, de 167 páginas de carreira (empresas). Saem 8 vagas de DBA/banco de dados e ficam **248 vagas de dados** na análise. Uma segunda execução no mesmo dia recebeu as mesmas 262 respostas da API (somando os termos) e gravou 0 vagas novas: a deduplicação pelo id funciona.
- **Pouca vaga júnior:** 19 vagas júnior (7,7%) contra 86 sênior (34,7%) e 56 pleno (22,6%); 79 (31,9%) não dizem o nível no título. Para cada vaga júnior há 4,5 vagas sênior.
- **O que as vagas júnior pedem:** SQL em 16 das 19 (84,2%), Power BI em 14 (73,7%), Python em 14 (73,7%), ETL em 8 (42,1%), Excel em 6 (31,6%). Considerando todas as 248 vagas de dados, SQL aparece em 75,8%, Python em 62,1% e Power BI em 51,2%. Ferramentas de cloud aparecem menos nas vagas júnior: Databricks está em 27,0% de todas as vagas e em 10,5% das júnior; Azure, em 24,6% e 10,5%.
- **Modelo de trabalho:** híbrido 117 (47,2%), presencial 85 (34,3%), remoto 45 (18,1%). Nenhuma das 19 vagas júnior é remota (12 híbridas, 7 presenciais).
- **Cidades e RJ:** São Paulo concentra 92 das 206 vagas com cidade informada (44,7%). O Rio de Janeiro é a 2ª cidade, com 21 vagas (10,2%), e o estado do RJ é o 2º do ranking, com 22 vagas (10,7% das que informam estado): 21 na capital e 1 em Campos dos Goytacazes. Nenhuma vaga na Baixada Fluminense nesta coleta. Das 22 do RJ, 13 são híbridas e 9 presenciais.

| | |
|---|---|
| ![Vagas por cargo e nível](docs/02_vagas_cargo_nivel.png) | ![Modelo de trabalho](docs/03_modelo_trabalho.png) |
| ![Cidades com mais vagas](docs/04_top_cidades.png) | |

## Como executar

Pré-requisito: Python 3.12.

```bash
git clone https://github.com/FelipeBarboza1990/monitor-vagas-dados.git
cd monitor-vagas-dados
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

# coleta na Gupy, atualiza o banco e gera relatório e gráficos
python -m src.main

# só refaz relatório e gráficos com o banco que já existe (sem rede)
python -m src.main --sem-coleta

# testes
pytest
```

Quem usa [uv](https://docs.astral.sh/uv/) pode trocar `python` por `uv run python` (o `pyproject.toml` tem as mesmas versões do `requirements.txt`).

**Automação.** O workflow `.github/workflows/coleta_diaria.yml` roda todo dia às 11:00 UTC (08:00 em Brasília) e também pode ser disparado pela aba Actions. Ele instala as dependências, roda os testes, executa a coleta e faz commit de `data/`, `docs/` e `reports/` só quando algo mudou. O banco `data/vagas.db` (1,2 MB na primeira coleta) fica versionado de propósito, para o histórico ir se acumulando.

## Estrutura

```
monitor-vagas-dados/
├── .github/workflows/
│   └── coleta_diaria.yml   # coleta diária com commit automático
├── data/
│   └── vagas.db            # SQLite com as vagas e o histórico de coletas
├── docs/                   # gráficos PNG gerados por src/graficos.py
├── reports/
│   └── relatorio.md        # relatório gerado a cada execução
├── src/
│   ├── config.py           # URL, termos de busca, pausas, caminhos, siglas das UFs
│   ├── coleta.py           # cliente da busca da Gupy: paginação, pausa e retry
│   ├── storage.py          # SQLite: schema, upsert e leitura
│   ├── classificacao.py    # regex de cargo, nível, modelo e habilidades
│   ├── analises.py         # agregações em pandas
│   ├── graficos.py         # quatro gráficos em docs/
│   ├── relatorio.py        # monta o relatorio.md
│   └── main.py             # ponto de entrada (coleta + relatório)
└── tests/                  # pytest, sem rede
```

## Testes

`pytest` roda 53 testes, sem acesso à rede:

- `tests/test_coleta.py`: páginas da API simuladas com mock; paginação até a página incompleta, parada em página vazia mesmo com `total` maior, nova tentativa em 429/erro de conexão com espera crescente, erro sem repetir em 404, cidade vazia virando nulo.
- `tests/test_storage.py`: SQLite em memória; gravar duas vezes não duplica, a mesma vaga vinda de dois termos vira uma linha, uma nova coleta atualiza a vaga sem perder a data da primeira coleta, e a coleta de vários termos conta só as vagas novas.
- `tests/test_classificacao.py`: variações de escrita das habilidades (PowerBI, PySpark, BigQuery, Inglês com acento), falsos positivos (excelência, NoSQL, digital), níveis por sigla e algarismo romano, cargos e exclusão de DBA.
- `tests/test_analises.py`: 6 vagas com resultado conhecido; percentuais de habilidades nas vagas júnior e no total, tabela cargo x nível, modelo de trabalho, ranking de cidades com destaque do RJ.

## Limitações

- **Só a Gupy.** Vagas do LinkedIn, Indeed, Catho e sites próprios das empresas não entram. A Gupy é muito usada por empresas médias e grandes, então o retrato puxa para esse perfil. A amostra da primeira coleta é pequena (248 vagas de dados, 19 júnior); os percentuais das vagas júnior mudam bastante com poucas vagas a mais ou a menos.
- **Busca pelo título.** A Gupy procura o termo no nome da vaga. Vagas de dados com títulos como "Analista de Planejamento" sem a palavra "dados" ficam de fora.
- **Rota não documentada.** A rota de busca é pública, mas não é uma API oficial com contrato. Se a Gupy mudar o formato, a coleta falha com erro claro e o workflow do dia fica vermelho.
- **Regex não entende contexto.** "Estatística" conta tanto quem pede conhecimento em estatística quanto quem aceita formação em Estatística. "Desejável" e "obrigatório" contam igual. Algumas descrições chegam com palavras coladas (por exemplo "machine learninginformações"), o que pode esconder uma habilidade no fim de uma frase.
- **Nível pelo título.** 31,9% das vagas não dizem o nível no título; o projeto não tenta adivinhar pela descrição. Títulos com mais de um nível ("PL/SR", "Júnior, Pleno ou Sênior") ficam com o primeiro citado.
- **Vagas parecidas contam separado.** A mesma vaga publicada para regiões diferentes (por exemplo, uma consultoria com a mesma vaga para RJ, SP e Nordeste) tem ids diferentes na Gupy e conta como vagas distintas. Vagas de banco de talentos (35 das 248) também entram.
- **Histórico curto.** Na primeira coleta todas as vagas estão abertas. As análises de tempo (quanto tempo uma vaga fica aberta, se as vagas júnior crescem) só ficam possíveis depois de algumas semanas de coleta diária, usando as colunas `primeira_coleta` e `ultima_coleta`.

## Autor

**Felipe Barboza** · [LinkedIn](https://www.linkedin.com/in/felipe-barboza) · [GitHub](https://github.com/FelipeBarboza1990)

Licença MIT.
