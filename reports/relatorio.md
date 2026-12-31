# Relatório de vagas de dados (Gupy)

Gerado em 31/12/2026. Coletas de 23/12/2026 a 31/12/2026.

- Vagas distintas no banco: 291, de 188 páginas de carreira (empresas)
- Vagas da área de dados analisadas (sem DBA/banco de dados): 282
- Dessas, ainda abertas na última coleta: 249
- Vagas júnior: 25

## Habilidades nas vagas júnior

![Habilidades nas vagas júnior](../docs/01_skills_junior.png)

| Habilidade | Vagas júnior | % júnior | Todas as vagas | % todas |
|---|---|---|---|---|
| SQL | 21 | 84,0% | 211 | 74,8% |
| Python | 19 | 76,0% | 175 | 62,1% |
| Power BI | 17 | 68,0% | 141 | 50,0% |
| ETL | 10 | 40,0% | 85 | 30,1% |
| Estatística | 9 | 36,0% | 125 | 44,3% |
| Excel | 8 | 32,0% | 74 | 26,2% |
| Git | 8 | 32,0% | 70 | 24,8% |
| Machine Learning | 6 | 24,0% | 67 | 23,8% |
| Pandas | 6 | 24,0% | 32 | 11,3% |
| GCP | 5 | 20,0% | 57 | 20,2% |
| Tableau | 4 | 16,0% | 29 | 10,3% |
| AWS | 3 | 12,0% | 62 | 22,0% |
| Airflow | 3 | 12,0% | 27 | 9,6% |
| Azure | 3 | 12,0% | 69 | 24,5% |
| Docker | 3 | 12,0% | 12 | 4,3% |

## Vagas por cargo e nível

![Vagas por cargo e nível](../docs/02_vagas_cargo_nivel.png)

| Cargo | Estágio | Júnior | Pleno | Sênior | Especialista/liderança | Não informado | Total |
|---|---|---|---|---|---|---|---|
| Análise de dados | 0 | 10 | 39 | 46 | 0 | 42 | 137 |
| Engenharia de dados | 3 | 8 | 10 | 23 | 0 | 20 | 64 |
| Ciência de dados | 0 | 2 | 11 | 18 | 4 | 8 | 43 |
| BI | 3 | 5 | 7 | 10 | 0 | 10 | 35 |
| Desenvolvimento Python | 0 | 0 | 0 | 0 | 0 | 3 | 3 |

Por nível: Sênior 97 (34,4%), Não informado 83 (29,4%), Pleno 67 (23,8%), Júnior 25 (8,9%), Estágio 6 (2,1%), Especialista/liderança 4 (1,4%).

## Modelo de trabalho

![Modelo de trabalho](../docs/03_modelo_trabalho.png)

| Modelo | Vagas | % |
|---|---|---|
| Híbrido | 131 | 46,5% |
| Presencial | 99 | 35,1% |
| Remoto | 51 | 18,1% |
| Não informado | 1 | 0,4% |

Vagas júnior por modelo: Híbrido (13), Presencial (10), Remoto (2).

## Cidades e o estado do RJ

![Cidades com mais vagas](../docs/04_top_cidades.png)

| Cidade | Vagas | % das vagas com cidade |
|---|---|---|
| São Paulo/SP | 103 | 44,0% |
| Rio de Janeiro/RJ | 22 | 9,4% |
| Belo Horizonte/MG | 13 | 5,6% |
| Porto Alegre/RS | 12 | 5,1% |
| Barueri/SP | 7 | 3,0% |
| Campinas/SP | 7 | 3,0% |
| Curitiba/PR | 6 | 2,6% |
| Fortaleza/CE | 5 | 2,1% |
| Taboão da Serra/SP | 5 | 2,1% |
| Recife/PE | 3 | 1,3% |

Estado do RJ: 23 de 234 vagas com estado informado (9,8%), 2º estado no ranking. Cidades: Rio de Janeiro (22), Campos dos Goytacazes (1). Modelo: Híbrido (13), Presencial (10).

Fonte: busca pública de vagas do portal da Gupy (portal.gupy.io). Cargo, nível e habilidades são classificados por regex sobre o título e a descrição (ver `src/classificacao.py`).
