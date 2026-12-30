# Relatório de vagas de dados (Gupy)

Gerado em 30/12/2026. Coletas de 23/12/2026 a 30/12/2026.

- Vagas distintas no banco: 285, de 184 páginas de carreira (empresas)
- Vagas da área de dados analisadas (sem DBA/banco de dados): 276
- Dessas, ainda abertas na última coleta: 246
- Vagas júnior: 25

## Habilidades nas vagas júnior

![Habilidades nas vagas júnior](../docs/01_skills_junior.png)

| Habilidade | Vagas júnior | % júnior | Todas as vagas | % todas |
|---|---|---|---|---|
| SQL | 21 | 84,0% | 206 | 74,6% |
| Python | 19 | 76,0% | 171 | 62,0% |
| Power BI | 17 | 68,0% | 141 | 51,1% |
| ETL | 10 | 40,0% | 82 | 29,7% |
| Estatística | 9 | 36,0% | 123 | 44,6% |
| Excel | 8 | 32,0% | 74 | 26,8% |
| Git | 8 | 32,0% | 69 | 25,0% |
| Machine Learning | 6 | 24,0% | 65 | 23,6% |
| Pandas | 6 | 24,0% | 32 | 11,6% |
| GCP | 5 | 20,0% | 54 | 19,6% |
| Tableau | 4 | 16,0% | 29 | 10,5% |
| AWS | 3 | 12,0% | 59 | 21,4% |
| Airflow | 3 | 12,0% | 26 | 9,4% |
| Azure | 3 | 12,0% | 67 | 24,3% |
| Docker | 3 | 12,0% | 12 | 4,3% |

## Vagas por cargo e nível

![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)

| Cargo | Estágio | Júnior | Pleno | Sênior | Especialista/liderança | Não informado | Total |
|---|---|---|---|---|---|---|---|
| Análise de dados | 0 | 10 | 38 | 46 | 0 | 42 | 136 |
| Engenharia de dados | 3 | 8 | 10 | 20 | 0 | 20 | 61 |
| Ciência de dados | 0 | 2 | 11 | 18 | 4 | 8 | 43 |
| BI | 3 | 5 | 6 | 9 | 0 | 10 | 33 |
| Desenvolvimento Python | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

Por nível: Sênior 93 (33,7%), Não informado 83 (30,1%), Pleno 65 (23,6%), Júnior 25 (9,1%), Estágio 6 (2,2%), Especialista/liderança 4 (1,4%).

## Modelo de trabalho

![Modelo de trabalho](../docs/03_modelo_trabalho.png)

| Modelo | Vagas | % |
|---|---|---|
| Híbrido | 127 | 46,0% |
| Presencial | 99 | 35,9% |
| Remoto | 49 | 17,8% |
| Não informado | 1 | 0,4% |

Vagas júnior por modelo: Híbrido (13), Presencial (10), Remoto (2).

## Cidades e o estado do RJ

![Cidades com mais vagas](../docs/04_top_cidades.png)

| Cidade | Vagas | % das vagas com cidade |
|---|---|---|
| São Paulo/SP | 100 | 43,5% |
| Rio de Janeiro/RJ | 22 | 9,6% |
| Belo Horizonte/MG | 13 | 5,7% |
| Porto Alegre/RS | 12 | 5,2% |
| Barueri/SP | 7 | 3,0% |
| Campinas/SP | 7 | 3,0% |
| Curitiba/PR | 6 | 2,6% |
| Fortaleza/CE | 5 | 2,2% |
| Taboão da Serra/SP | 5 | 2,2% |
| Recife/PE | 3 | 1,3% |

Estado do RJ: 23 de 230 vagas com estado informado (10,0%), 2º estado no ranking. Cidades: Rio de Janeiro (22), Campos dos Goytacazes (1). Modelo: Híbrido (13), Presencial (10).

Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e habilidades são classificados por regex sobre o título e a descrição (ver `src/classificacao.py`).
