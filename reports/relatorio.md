# Relatório de vagas de dados (Gupy)

Gerado em 29/12/2026. Coletas de 23/12/2026 a 29/12/2026.

- Vagas distintas no banco: 279, de 181 páginas de carreira (empresas)
- Vagas da área de dados analisadas (sem DBA/banco de dados): 270
- Dessas, ainda abertas na última coleta: 241
- Vagas júnior: 24

## Habilidades nas vagas júnior

![Habilidades nas vagas júnior](../docs/01_skills_junior.png)

| Habilidade | Vagas júnior | % júnior | Todas as vagas | % todas |
|---|---|---|---|---|
| SQL | 20 | 83,3% | 202 | 74,8% |
| Python | 18 | 75,0% | 169 | 62,6% |
| Power BI | 16 | 66,7% | 137 | 50,7% |
| ETL | 10 | 41,7% | 82 | 30,4% |
| Estatística | 9 | 37,5% | 121 | 44,8% |
| Excel | 7 | 29,2% | 72 | 26,7% |
| Git | 7 | 29,2% | 67 | 24,8% |
| Machine Learning | 6 | 25,0% | 65 | 24,1% |
| GCP | 5 | 20,8% | 54 | 20,0% |
| Pandas | 5 | 20,8% | 31 | 11,5% |
| Tableau | 4 | 16,7% | 29 | 10,7% |
| AWS | 3 | 12,5% | 59 | 21,9% |
| Airflow | 3 | 12,5% | 26 | 9,6% |
| Azure | 3 | 12,5% | 66 | 24,4% |
| Docker | 3 | 12,5% | 12 | 4,4% |

## Vagas por cargo e nível

![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)

| Cargo | Estágio | Júnior | Pleno | Sênior | Especialista/liderança | Não informado | Total |
|---|---|---|---|---|---|---|---|
| Análise de dados | 0 | 10 | 35 | 46 | 0 | 41 | 132 |
| Engenharia de dados | 3 | 8 | 10 | 20 | 0 | 19 | 60 |
| Ciência de dados | 0 | 2 | 11 | 18 | 4 | 8 | 43 |
| BI | 3 | 4 | 6 | 9 | 0 | 10 | 32 |
| Desenvolvimento Python | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

Por nível: Sênior 93 (34,4%), Não informado 81 (30,0%), Pleno 62 (23,0%), Júnior 24 (8,9%), Estágio 6 (2,2%), Especialista/liderança 4 (1,5%).

## Modelo de trabalho

![Modelo de trabalho](../docs/03_modelo_trabalho.png)

| Modelo | Vagas | % |
|---|---|---|
| Híbrido | 127 | 47,0% |
| Presencial | 93 | 34,4% |
| Remoto | 49 | 18,1% |
| Não informado | 1 | 0,4% |

Vagas júnior por modelo: Híbrido (13), Presencial (9), Remoto (2).

## Cidades e o estado do RJ

![Cidades com mais vagas](../docs/04_top_cidades.png)

| Cidade | Vagas | % das vagas com cidade |
|---|---|---|
| São Paulo/SP | 99 | 44,2% |
| Rio de Janeiro/RJ | 21 | 9,4% |
| Belo Horizonte/MG | 13 | 5,8% |
| Porto Alegre/RS | 12 | 5,4% |
| Barueri/SP | 7 | 3,1% |
| Campinas/SP | 7 | 3,1% |
| Curitiba/PR | 6 | 2,7% |
| Fortaleza/CE | 5 | 2,2% |
| Taboão da Serra/SP | 5 | 2,2% |
| Recife/PE | 3 | 1,3% |

Estado do RJ: 22 de 224 vagas com estado informado (9,8%), 2º estado no ranking. Cidades: Rio de Janeiro (21), Campos dos Goytacazes (1). Modelo: Híbrido (13), Presencial (9).

Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e habilidades são classificados por regex sobre o título e a descrição (ver `src/classificacao.py`).
