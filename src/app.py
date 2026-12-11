"""Painel do Observatório Climático Local.

Uso: streamlit run src/app.py  (rode depois de coleta.py e banco.py)
"""

import streamlit as st

from banco import conectar, executar
from config import CIDADE_NOME, DATA_FIM, DATA_INICIO, LATITUDE, LONGITUDE

st.set_page_config(page_title="Observatório Climático Local", layout="wide")

con = conectar(somente_leitura=True)
kpis = executar(con, "kpis").iloc[0]
registros = executar(con, "registros")
p1 = executar(con, "p1_temperatura_maxima")          # pode ter mais de um dia (empate)
p2 = executar(con, "p2_dias_mais_chuvosos")
p3 = executar(con, "p3_amplitude_termica")
amplitude_media = executar(con, "p3_amplitude_media").iloc[0].amplitude_media_c
quentes = executar(con, "dias_quentes")
con.close()

NORMAL_SETEMBRO_MM = 83  # normal climatológica de setembro, INMET (Mirante de Santana)

# Faixas adotadas neste projeto para traduzir o total diário de chuva (mm) em palavras.
# Incluídas depois da devolutiva: "não tenho noção do que é 20 mm ou 100 mm".
FAIXAS_CHUVA = [(1, "sem chuva ou garoa"), (10, "fraca"), (25, "moderada"), (50, "forte")]


def intensidade(mm):
    if mm is None or mm != mm:  # ausente (NaN): não é zero
        return "sem dado"
    for limite, rotulo in FAIXAS_CHUVA:
        if mm < limite:
            return rotulo
    return "muito forte"


LEGENDA_CHUVA = (
    "**Como ler os milímetros:** 1 mm de chuva = 1 litro de água em cada metro quadrado de chão. "
    "Total do dia: menos de 1 mm = sem chuva ou garoa · 1 a 10 mm = fraca · 10 a 25 mm = moderada · "
    "25 a 50 mm = forte · 50 mm ou mais = muito forte. Faixas aproximadas, adotadas neste projeto para "
    "facilitar a leitura."
)

inicio = registros["data"].min().strftime("%d/%m/%Y")
fim = registros["data"].max().strftime("%d/%m/%Y")

st.title("Observatório Climático Local")
st.caption(f"{CIDADE_NOME} (lat. {LATITUDE}, long. {LONGITUDE}) · {inicio} a {fim} · "
           "Fonte: API histórica Open-Meteo")

# Três indicadores
c1, c2, c3 = st.columns(3)
c1.metric("Média das temperaturas máximas", f"{kpis.kpi1_media_max_c:.1f} °C",
          help="Média das 30 máximas diárias: como foi uma tarde típica do mês. "
               "Não é o dia mais quente (esse está na pergunta 1).")
c2.metric("Precipitação total", f"{kpis.kpi2_precipitacao_total_mm:.1f} mm")
c3.metric("Dias com chuva (≥ 1 mm)", f"{int(kpis.kpi3_dias_com_chuva)} de {len(registros)}")

# Contexto do período
st.warning(
    f"**Setembro de 2026 não foi um mês típico.** A Open-Meteo estima {kpis.kpi2_precipitacao_total_mm:.1f} mm "
    f"de chuva, cerca de {kpis.kpi2_precipitacao_total_mm / NORMAL_SETEMBRO_MM:.1f} vezes a normal de setembro "
    f"({NORMAL_SETEMBRO_MM} mm). A estação do INMET no Mirante de Santana mediu ainda mais: 304,6 mm só até 22/09, "
    "o setembro mais chuvoso em 83 anos de medição. De 26 a 30/09 a cidade esteve sob **alerta vermelho de onda "
    "de calor** do INMET."
)

# Dois gráficos
serie = registros.set_index("data")
g1, g2 = st.columns(2)
with g1:
    st.subheader("Temperatura mínima e máxima diária (°C)")
    st.line_chart(serie[["temperatura_min", "temperatura_max"]].rename(
        columns={"temperatura_min": "Mínima", "temperatura_max": "Máxima"}))
with g2:
    st.subheader("Precipitação diária (mm)")
    st.bar_chart(serie["precipitacao"])
    st.caption(LEGENDA_CHUVA)

# Perguntas analíticas
st.header("Perguntas analíticas")
st.markdown("**1. Qual foi a maior temperatura do período e em qual dia?**")
dias_p1 = ", ".join(f"{d:%d/%m/%Y}" for d in p1["data"])
st.write(f"{p1.temperatura_max_c.iloc[0]:.1f} °C, em {dias_p1}.")

st.markdown("**2. Quais foram os dias mais chuvosos?**")
if p2.empty:
    st.write("Nenhum dia com pelo menos 1 mm de chuva no período.")
else:
    st.dataframe(p2.assign(data=p2["data"].dt.strftime("%d/%m/%Y"),
                           intensidade=p2["precipitacao_mm"].map(intensidade))
                 .rename(columns={"data": "Dia", "precipitacao_mm": "Chuva (mm)",
                                  "intensidade": "Intensidade"}), hide_index=True)

st.markdown("**3. Quais dias tiveram a maior diferença entre mínima e máxima?**")
st.write(f"Amplitude térmica média do período: {amplitude_media:.1f} °C.")
st.dataframe(p3.assign(data=p3["data"].dt.strftime("%d/%m/%Y"))
             .rename(columns={"data": "Dia", "min_c": "Mínima (°C)", "max_c": "Máxima (°C)",
                              "amplitude_c": "Amplitude (°C)"}), hide_index=True)

# Destaque para a Educação Física
st.header("Dias de calor (máxima de 30 °C ou mais)")
if quentes.empty:
    st.write("Nenhum dia com máxima de 30 °C ou mais no período.")
else:
    st.write(f"{len(quentes)} dia(s) com máxima de pelo menos 30 °C. Eles coincidem com o alerta vermelho "
             "de onda de calor do INMET (26 a 30/09), período em que atividades físicas ao sol pedem mais cuidado.")
    st.dataframe(quentes.assign(data=quentes["data"].dt.strftime("%d/%m/%Y"))
                 .rename(columns={"data": "Dia", "min_c": "Mínima (°C)", "max_c": "Máxima (°C)",
                                  "precipitacao_mm": "Chuva (mm)"}), hide_index=True)

# Tabela de registros
st.header("Registros diários")
st.dataframe(registros.assign(data=registros["data"].dt.strftime("%d/%m/%Y"),
                              intensidade=registros["precipitacao"].map(intensidade)).rename(columns={
    "data": "Data", "temperatura_min": "Mínima (°C)", "temperatura_max": "Máxima (°C)",
    "precipitacao": "Precipitação (mm)", "intensidade": "Chuva"}), hide_index=True, width="stretch")

# Limitações
st.header("Como ler estes dados")
st.info(
    "- Os dados são **históricos** e descrevem o que já aconteceu. Não são previsão do tempo.\n"
    "- A Open-Meteo estima os valores a partir de modelos e reanálises para um ponto da grade, "
    "não de uma estação meteorológica instalada no bairro. Em setembro de 2026 ela estimou menos chuva "
    "do que a estação do INMET no Mirante de Santana mediu.\n"
    "- O recorte é de apenas 30 dias, curto para falar em tendência climática.\n"
    "- Dias sem dado aparecem em branco: ausência de dado não é o mesmo que zero."
)
