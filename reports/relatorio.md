# Relatório de vagas de dados (Gupy)

Gerado em 28/12/2026. Coletas de 23/12/2026 a 28/12/2026.

- Vagas distintas no banco: 273, de 177 páginas de carreira (empresas)
- Vagas da área de dados analisadas (sem DBA/banco de dados): 264
- Dessas, ainda abertas na última coleta: 241
- Vagas júnior: 23

## Habilidades nas vagas júnior

![Habilidades nas vagas júnior](../docs/01_skills_junior.png)

| Habilidade | Vagas júnior | % júnior | Todas as vagas | % todas |
|---|---|---|---|---|
| SQL | 19 | 82,6% | 199 | 75,4% |
| Python | 17 | 73,9% | 164 | 62,1% |
| Power BI | 15 | 65,2% | 134 | 50,8% |
| ETL | 10 | 43,5% | 79 | 29,9% |
| Estatística | 8 | 34,8% | 118 | 44,7% |
| Git | 7 | 30,4% | 66 | 25,0% |
| Excel | 6 | 26,1% | 69 | 26,1% |
| Machine Learning | 6 | 26,1% | 64 | 24,2% |
| GCP | 5 | 21,7% | 53 | 20,1% |
| Pandas | 5 | 21,7% | 31 | 11,7% |
| AWS | 3 | 13,0% | 57 | 21,6% |
| Airflow | 3 | 13,0% | 26 | 9,8% |
| Azure | 3 | 13,0% | 64 | 24,2% |
| Docker | 3 | 13,0% | 12 | 4,5% |
| Looker | 3 | 13,0% | 20 | 7,6% |

## Vagas por cargo e nível

![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)

| Cargo | Estágio | Júnior | Pleno | Sênior | Especialista/liderança | Não informado | Total |
|---|---|---|---|---|---|---|---|
| Análise de dados | 0 | 9 | 35 | 46 | 0 | 40 | 130 |
| Engenharia de dados | 3 | 8 | 10 | 20 | 0 | 19 | 60 |
| Ciência de dados | 0 | 2 | 11 | 17 | 4 | 8 | 42 |
| BI | 3 | 4 | 5 | 8 | 0 | 9 | 29 |
| Desenvolvimento Python | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

Por nível: Sênior 91 (34,5%), Não informado 79 (29,9%), Pleno 61 (23,1%), Júnior 23 (8,7%), Estágio 6 (2,3%), Especialista/liderança 4 (1,5%).

## Modelo de trabalho

![Modelo de trabalho](../docs/03_modelo_trabalho.png)

| Modelo | Vagas | % |
|---|---|---|
| Híbrido | 125 | 47,3% |
| Presencial | 90 | 34,1% |
| Remoto | 48 | 18,2% |
| Não informado | 1 | 0,4% |

Vagas júnior por modelo: Híbrido (13), Presencial (8), Remoto (2).

## Cidades e o estado do RJ

![Cidades com mais vagas](../docs/04_top_cidades.png)

| Cidade | Vagas | % das vagas com cidade |
|---|---|---|
| São Paulo/SP | 99 | 45,2% |
| Rio de Janeiro/RJ | 21 | 9,6% |
| Belo Horizonte/MG | 13 | 5,9% |
| Porto Alegre/RS | 11 | 5,0% |
| Campinas/SP | 7 | 3,2% |
| Barueri/SP | 6 | 2,7% |
| Curitiba/PR | 6 | 2,7% |
| Fortaleza/CE | 5 | 2,3% |
| Recife/PE | 3 | 1,4% |
| Taboão da Serra/SP | 3 | 1,4% |

Estado do RJ: 22 de 219 vagas com estado informado (10,0%), 2º estado no ranking. Cidades: Rio de Janeiro (21), Campos dos Goytacazes (1). Modelo: Híbrido (13), Presencial (9).

Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e habilidades são classificados por regex sobre o título e a descrição (ver `src/classificacao.py`).
