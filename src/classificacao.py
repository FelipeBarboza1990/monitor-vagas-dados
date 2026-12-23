"""Regras de classificação: cargo, nível, modelo de trabalho e habilidades pedidas.

Tudo é feito com expressões regulares sobre o texto normalizado (minúsculo, sem acento
e sem entidades HTML), para que "Sênior", "SENIOR" e "senior" caiam na mesma regra.
"""

import html
import re
import unicodedata

import pandas as pd


def normalizar(texto: str | None) -> str:
    """Converte para minúsculas, tira acentos e decodifica entidades HTML (&nbsp;, &amp;)."""
    if not texto:
        return ""
    texto = html.unescape(texto).replace("\xa0", " ")
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return sem_acento.lower()


# Cargo pelo título. A ordem importa: vale a primeira regra que bater.
# "Banco de dados"/DBA vem primeiro porque é outra carreira (administração de banco)
# e cairia em "Análise de dados" só por ter a palavra "dados".
REGRAS_CARGO = [
    ("Outros", r"banco de dados|\bdba\b|\bdbre\b"),
    ("Engenharia de dados", r"engenh(?:eir[oa]|aria)\b.*\bdados\b|data engineer"),
    ("Ciência de dados", r"cientista|ciencia de dados|data scien"),
    ("BI", r"\bbi\b|business intelligence|power ?bi"),
    ("Desenvolvimento Python", r"desenvolvedor|developer|python"),
    ("Análise de dados", r"\bdados\b|\bdata\b|analytics"),
]

# Nível pelo título. Também vale a primeira regra: "Engenheiro de Dados PL/SR" vira Pleno.
# Algarismos romanos são comuns em plano de cargos: I = júnior, II = pleno, III/IV = sênior.
REGRAS_NIVEL = [
    ("Estágio", r"estagi|estudante|aprendiz|trainee"),
    ("Júnior", r"\bjunior\b|\bjr\b|\bi\b|recem.formad"),
    ("Pleno", r"\bpleno\b|\bpl\b|\bii\b"),
    ("Sênior", r"\bsenior\b|\bsr\b|\biii\b|\biv\b"),
    ("Especialista/liderança", r"especialista|tech lead|\blider|coordenador|gerente|\bhead\b"),
]
TIPOS_ESTAGIO = {"vacancy_type_internship", "vacancy_type_apprentice"}
ORDEM_NIVEIS = [nome for nome, _ in REGRAS_NIVEL] + ["Não informado"]

MODELOS_TRABALHO = {"remote": "Remoto", "hybrid": "Híbrido", "on-site": "Presencial"}

# Dicionário de habilidades: nome exibido -> regex aplicada a título + descrição normalizados.
# \b evita falsos positivos como "excelência" (Excel) e "NoSQL" (SQL).
SKILLS = {
    "SQL": r"\bsql\b|\bmysql\b|\bpostgres",
    "Python": r"\bpython\b",
    "Excel": r"\bexcel\b",
    "Power BI": r"\bpower ?bi\b",
    "Tableau": r"\btableau\b",
    "Looker": r"\blooker\b",
    "Qlik": r"\bqlik",
    "Spark": r"\b(?:py)?spark\b",
    "Databricks": r"\bdatabricks\b",
    "AWS": r"\baws\b|amazon web services",
    "Azure": r"\bazure\b",
    "GCP": r"\bgcp\b|google cloud|\bbigquery\b",
    "dbt": r"\bdbt\b",
    "Airflow": r"\bairflow\b",
    "ETL": r"\betl\b|\belt\b",
    "Git": r"\bgit\b|\bgithub\b|\bgitlab\b",
    "Docker": r"\bdocker\b",
    "Pandas": r"\bpandas\b",
    "VBA": r"\bvba\b",
    "Estatística": r"\bestatistic",
    "Machine Learning": r"machine learning|aprendizado de maquina|\bml\b",
    "Inglês": r"\bingles\b|\benglish\b",
}
_SKILLS_COMPILADAS = {nome: re.compile(padrao) for nome, padrao in SKILLS.items()}


def primeira_regra(texto: str, regras: list[tuple[str, str]], padrao: str) -> str:
    """Devolve o nome da primeira regra cuja regex aparece no texto, ou `padrao`."""
    for nome, regex in regras:
        if re.search(regex, texto):
            return nome
    return padrao


def classificar_cargo(titulo: str | None) -> str:
    """Família do cargo a partir do título da vaga."""
    return primeira_regra(normalizar(titulo), REGRAS_CARGO, "Outros")


def classificar_nivel(titulo: str | None, tipo: str | None = None) -> str:
    """Nível da vaga pelo título; vagas do tipo estágio na Gupy contam como Estágio."""
    if tipo in TIPOS_ESTAGIO:
        return "Estágio"
    return primeira_regra(normalizar(titulo), REGRAS_NIVEL, "Não informado")


def traduzir_modelo(modelo: str | None) -> str:
    """remote/hybrid/on-site -> Remoto/Híbrido/Presencial."""
    return MODELOS_TRABALHO.get(modelo, "Não informado")


def extrair_skills(texto: str | None) -> list[str]:
    """Lista as habilidades do dicionário que aparecem no texto (cada uma no máximo uma vez)."""
    normalizado = normalizar(texto)
    return [nome for nome, regex in _SKILLS_COMPILADAS.items() if regex.search(normalizado)]


def enriquecer(vagas: pd.DataFrame) -> pd.DataFrame:
    """Acrescenta cargo, nível, modelo, UF e uma coluna booleana por habilidade."""
    df = vagas.copy()
    df["cargo"] = df["titulo"].map(classificar_cargo)
    df["nivel"] = [classificar_nivel(t, tp) for t, tp in zip(df["titulo"], df["tipo"])]
    df["modelo"] = df["modelo_trabalho"].map(traduzir_modelo)
    texto = df["titulo"].fillna("") + " " + df["descricao"].fillna("")
    skills = texto.map(extrair_skills)
    for nome in SKILLS:
        df[nome] = skills.map(lambda lista, nome=nome: nome in lista)
    return df
