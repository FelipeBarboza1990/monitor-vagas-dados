# Relatório de vagas de dados (Gupy)

Gerado em 23/12/2026. Coletas de 23/12/2026 a 23/12/2026.

- Vagas distintas no banco: 256, de 167 páginas de carreira (empresas)
- Vagas da área de dados analisadas (sem DBA/banco de dados): 248
- Dessas, ainda abertas na última coleta: 248
- Vagas júnior: 19

## Habilidades nas vagas júnior

![Habilidades nas vagas júnior](../docs/01_skills_junior.png)

| Habilidade | Vagas júnior | % júnior | Todas as vagas | % todas |
|---|---|---|---|---|
| SQL | 16 | 84,2% | 188 | 75,8% |
| Power BI | 14 | 73,7% | 127 | 51,2% |
| Python | 14 | 73,7% | 154 | 62,1% |
| ETL | 8 | 42,1% | 76 | 30,6% |
| Estatística | 7 | 36,8% | 112 | 45,2% |
| Excel | 6 | 31,6% | 65 | 26,2% |
| Machine Learning | 6 | 31,6% | 62 | 25,0% |
| Git | 5 | 26,3% | 62 | 25,0% |
| Pandas | 4 | 21,1% | 29 | 11,7% |
| GCP | 3 | 15,8% | 51 | 20,6% |
| Looker | 3 | 15,8% | 19 | 7,7% |
| Tableau | 3 | 15,8% | 26 | 10,5% |
| Airflow | 2 | 10,5% | 25 | 10,1% |
| Azure | 2 | 10,5% | 61 | 24,6% |
| Databricks | 2 | 10,5% | 67 | 27,0% |

## Vagas por cargo e nível

![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)

| Cargo | Estágio | Júnior | Pleno | Sênior | Especialista/liderança | Não informado | Total |
|---|---|---|---|---|---|---|---|
| Análise de dados | 0 | 8 | 31 | 43 | 0 | 40 | 122 |
| Engenharia de dados | 3 | 6 | 10 | 20 | 0 | 19 | 58 |
| Ciência de dados | 0 | 1 | 10 | 17 | 3 | 8 | 39 |
| BI | 2 | 4 | 5 | 6 | 0 | 9 | 26 |
| Desenvolvimento Python | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

Por nível: Sênior 86 (34,7%), Não informado 79 (31,9%), Pleno 56 (22,6%), Júnior 19 (7,7%), Estágio 5 (2,0%), Especialista/liderança 3 (1,2%).

## Modelo de trabalho

![Modelo de trabalho](../docs/03_modelo_trabalho.png)

| Modelo | Vagas | % |
|---|---|---|
| Híbrido | 117 | 47,2% |
| Presencial | 85 | 34,3% |
| Remoto | 45 | 18,1% |
| Não informado | 1 | 0,4% |

Vagas júnior por modelo: Híbrido (12), Presencial (7).

## Cidades e o estado do RJ

![Cidades com mais vagas](../docs/04_top_cidades.png)

| Cidade | Vagas | % das vagas com cidade |
|---|---|---|
| São Paulo/SP | 92 | 44,7% |
| Rio de Janeiro/RJ | 21 | 10,2% |
| Belo Horizonte/MG | 12 | 5,8% |
| Porto Alegre/RS | 11 | 5,3% |
| Campinas/SP | 7 | 3,4% |
| Barueri/SP | 6 | 2,9% |
| Curitiba/PR | 6 | 2,9% |
| Fortaleza/CE | 5 | 2,4% |
| Recife/PE | 3 | 1,5% |
| Anápolis/GO | 2 | 1,0% |

Estado do RJ: 22 de 206 vagas com estado informado (10,7%), 2º estado no ranking. Cidades: Rio de Janeiro (21), Campos dos Goytacazes (1). Modelo: Híbrido (13), Presencial (9).

Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e habilidades são classificados por regex sobre o título e a descrição (ver `src/classificacao.py`).
