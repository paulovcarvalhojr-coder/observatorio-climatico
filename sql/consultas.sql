-- Consultas analíticas sobre a tabela clima_diario.
-- Cada consulta começa com "-- name:" para ser usada por banco.py e app.py.
-- Valores ausentes (NULL) são ignorados por AVG, SUM, MAX e MIN.

-- ===== Perguntas analíticas =====

-- name: p1_temperatura_maxima
-- P1: qual foi a maior temperatura do período e em qual dia (ou dias) ocorreu?
-- Compara com o MAX em vez de usar LIMIT 1: se dois dias empatarem no valor
-- máximo, os dois aparecem (LIMIT 1 mostraria só um, escolhido ao acaso).
SELECT data, temperatura_max AS temperatura_max_c
FROM clima_diario
WHERE temperatura_max = (SELECT MAX(temperatura_max) FROM clima_diario)
ORDER BY data;

-- name: p2_dias_mais_chuvosos
-- P2: quais foram os dias mais chuvosos (5 maiores, com pelo menos 1 mm)?
-- RANK() mantém empates na 5ª posição, que LIMIT 5 cortaria.
SELECT data, precipitacao AS precipitacao_mm
FROM clima_diario
WHERE precipitacao >= 1
QUALIFY RANK() OVER (ORDER BY precipitacao DESC) <= 5
ORDER BY precipitacao DESC, data;

-- name: p3_amplitude_termica
-- P3: quais dias tiveram a maior diferença entre a mínima e a máxima?
SELECT data, temperatura_min AS min_c, temperatura_max AS max_c,
       ROUND(temperatura_max - temperatura_min, 1) AS amplitude_c
FROM clima_diario
WHERE temperatura_min IS NOT NULL AND temperatura_max IS NOT NULL
QUALIFY RANK() OVER (ORDER BY ROUND(temperatura_max - temperatura_min, 1) DESC) <= 5
ORDER BY amplitude_c DESC, data;

-- name: p3_amplitude_media
-- Complemento da P3 (não é KPI): amplitude térmica média do período.
SELECT ROUND(AVG(temperatura_max - temperatura_min), 1) AS amplitude_media_c
FROM clima_diario;

-- ===== Destaque: dias de calor (contexto do alerta do INMET de 26 a 30/09) =====

-- name: dias_quentes
-- Dias com máxima de pelo menos 30 °C, úteis para o planejamento da Educação Física.
SELECT data, temperatura_min AS min_c, temperatura_max AS max_c, precipitacao AS precipitacao_mm
FROM clima_diario
WHERE temperatura_max >= 30
ORDER BY data;

-- ===== Indicadores (KPIs) =====

-- name: kpis
-- KPI 1 é a MÉDIA das máximas dos 30 dias (como foi um dia típico do mês).
-- Não confundir com a P1, que é o MAIOR valor (o dia mais quente).
SELECT
    ROUND(AVG(temperatura_max), 1)                    AS kpi1_media_max_c,
    ROUND(SUM(precipitacao), 1)                       AS kpi2_precipitacao_total_mm,
    COUNT(*) FILTER (WHERE precipitacao >= 1)         AS kpi3_dias_com_chuva,
    COUNT(*) FILTER (WHERE precipitacao IS NULL)      AS dias_sem_dado_chuva
FROM clima_diario;

-- ===== Tabela para os gráficos e a consulta dos registros =====

-- name: registros
SELECT data, temperatura_min, temperatura_max, precipitacao
FROM clima_diario
ORDER BY data;
