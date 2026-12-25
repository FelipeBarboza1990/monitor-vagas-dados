# Relatório de vagas de dados (Gupy)

Gerado em 25/12/2026. Coletas de 23/12/2026 a 25/12/2026.

- Vagas distintas no banco: 262, de 169 páginas de carreira (empresas)
- Vagas da área de dados analisadas (sem DBA/banco de dados): 253
- Dessas, ainda abertas na última coleta: 244
- Vagas júnior: 20

## Habilidades nas vagas júnior

![Habilidades nas vagas júnior](../docs/01_skills_junior.png)

| Habilidade | Vagas júnior | % júnior | Todas as vagas | % todas |
|---|---|---|---|---|
| SQL | 17 | 85,0% | 192 | 75,9% |
| Python | 15 | 75,0% | 158 | 62,5% |
| Power BI | 14 | 70,0% | 129 | 51,0% |
| ETL | 8 | 40,0% | 77 | 30,4% |
| Estatística | 8 | 40,0% | 113 | 44,7% |
| Excel | 6 | 30,0% | 66 | 26,1% |
| Machine Learning | 6 | 30,0% | 62 | 24,5% |
| Git | 5 | 25,0% | 63 | 24,9% |
| Pandas | 5 | 25,0% | 30 | 11,9% |
| GCP | 4 | 20,0% | 52 | 20,6% |
| Looker | 3 | 15,0% | 19 | 7,5% |
| Tableau | 3 | 15,0% | 26 | 10,3% |
| Airflow | 2 | 10,0% | 25 | 9,9% |
| Azure | 2 | 10,0% | 62 | 24,5% |
| Databricks | 2 | 10,0% | 68 | 26,9% |

## Vagas por cargo e nível

![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)

| Cargo | Estágio | Júnior | Pleno | Sênior | Especialista/liderança | Não informado | Total |
|---|---|---|---|---|---|---|---|
| Análise de dados | 0 | 8 | 31 | 45 | 0 | 40 | 124 |
| Engenharia de dados | 3 | 6 | 10 | 20 | 0 | 19 | 58 |
| Ciência de dados | 0 | 2 | 10 | 17 | 3 | 8 | 40 |
| BI | 2 | 4 | 5 | 8 | 0 | 9 | 28 |
| Desenvolvimento Python | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

Por nível: Sênior 90 (35,6%), Não informado 79 (31,2%), Pleno 56 (22,1%), Júnior 20 (7,9%), Estágio 5 (2,0%), Especialista/liderança 3 (1,2%).

## Modelo de trabalho

![Modelo de trabalho](../docs/03_modelo_trabalho.png)

| Modelo | Vagas | % |
|---|---|---|
| Híbrido | 120 | 47,4% |
| Presencial | 85 | 33,6% |
| Remoto | 47 | 18,6% |
| Não informado | 1 | 0,4% |

Vagas júnior por modelo: Híbrido (12), Presencial (7), Remoto (1).

## Cidades e o estado do RJ

![Cidades com mais vagas](../docs/04_top_cidades.png)

| Cidade | Vagas | % das vagas com cidade |
|---|---|---|
| São Paulo/SP | 93 | 44,5% |
| Rio de Janeiro/RJ | 21 | 10,0% |
| Belo Horizonte/MG | 13 | 6,2% |
| Porto Alegre/RS | 11 | 5,3% |
| Campinas/SP | 7 | 3,3% |
| Barueri/SP | 6 | 2,9% |
| Curitiba/PR | 6 | 2,9% |
| Fortaleza/CE | 5 | 2,4% |
| Recife/PE | 3 | 1,4% |
| Taboão da Serra/SP | 3 | 1,4% |

Estado do RJ: 22 de 209 vagas com estado informado (10,5%), 2º estado no ranking. Cidades: Rio de Janeiro (21), Campos dos Goytacazes (1). Modelo: Híbrido (13), Presencial (9).

Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e habilidades são classificados por regex sobre o título e a descrição (ver `src/classificacao.py`).
