---
title: "Atividade de Estudo 1 (AE1): Planejamento do projeto"
subtitle: "Observatório Climático Local"
author: "Paulo Vitor de Carvalho Junior · Projeto Integrador Extensionista 2 · Prof. Luiz Henrique"
date: "Novembro de 2026"
lang: pt-BR
---

# 1. Problema e necessidade extensionista

Em escolas públicas de São Paulo, boa parte das atividades acontece ao ar livre: aulas de Educação Física em quadras descobertas, recreio no pátio, gincanas e eventos. Calor forte, grande diferença de temperatura entre a manhã e a tarde e dias de chuva atrapalham essas atividades e exigem cuidados como hidratação, troca de horários, uso de espaços cobertos e roupas em camadas.

Hoje essas decisões costumam ser tomadas "no olho", sem informação organizada sobre como o tempo se comportou. **O problema que o projeto investiga é: como foram o calor, a variação de temperatura e a chuva em São Paulo durante um mês letivo, e com que frequência essas condições poderiam ter afetado atividades ao ar livre?**

A necessidade extensionista é transformar dados meteorológicos públicos em informações simples, visuais e confiáveis, que a comunidade escolar possa entender e usar para conversar sobre o planejamento das suas atividades.

# 2. Público-alvo e beneficiários

- **Público principal:** comunidade escolar de uma escola pública de São Paulo, ou seja, estudantes, professores de Educação Física e coordenação pedagógica.
- **Como será beneficiado:** receberá um painel e uma apresentação curta, em linguagem simples, com os principais números do mês (calor, chuva e variação de temperatura) e o que eles significam para atividades ao ar livre.
- **Participação:** o público será ouvido na devolutiva, avaliando se as informações foram compreensíveis e úteis e sugerindo melhorias.

# 3. Objetivos

**Objetivo geral:** construir um observatório climático local que colete, trate, armazene, analise e apresente dados meteorológicos históricos de São Paulo, apoiando a comunidade escolar no planejamento de atividades ao ar livre.

**Objetivos específicos:**

1. Coletar dados diários históricos da API Open-Meteo para a localidade e o período definidos, preservando a resposta original.
2. Tratar e validar os dados com Python e pandas, sem substituir ausências por zero.
3. Armazenar os dados em uma tabela no DuckDB, sem duplicação.
4. Responder a três perguntas analíticas e calcular três indicadores com SQL.
5. Apresentar os resultados em um painel Streamlit e em uma devolutiva à comunidade escolar.
6. Documentar todo o processo em um repositório no GitHub.

# 4. Recorte do projeto

| Item | Definição | Justificativa |
|---|---|---|
| Localidade | São Paulo - SP (latitude -23,55; longitude -46,63) | Cidade onde está a escola atendida; as coordenadas correspondem à região central do município |
| Período | 01/09/2026 a 30/09/2026 (30 dias consecutivos) | Mês completo de aulas, recente e com dados já disponíveis na API histórica |
| Variável 1 | Temperatura mínima diária (°C) | Mostra as manhãs frias e, junto com a máxima, permite calcular a amplitude térmica |
| Variável 2 | Temperatura máxima diária (°C) | Mostra o calor nas horas mais quentes, quando ocorrem muitas atividades externas |
| Variável 3 | Precipitação diária acumulada (mm) | Mostra os dias em que a chuva pode impedir atividades ao ar livre |

O recorte segue o limite do projeto: uma localidade, 30 dias consecutivos e até três variáveis, que serão guardadas em uma única tabela principal no banco.

# 5. Perguntas analíticas

| # | Pergunta | Por que importa para o público |
|---|---|---|
| P1 | Qual foi a maior temperatura do período e em qual dia ocorreu? | Identifica o dia mais quente, que exigiria mais hidratação e atividades na sombra |
| P2 | Quais foram os dias mais chuvosos do período? | Mostra quando a chuva mais atrapalharia o uso da quadra e do pátio |
| P3 | Quais dias tiveram a maior diferença entre a temperatura mínima e a máxima (amplitude térmica)? | Indica os dias de manhã fria e tarde quente, que pedem roupas em camadas |

# 6. Indicadores (KPIs) previstos

| Indicador | Definição | Cálculo previsto | Unidade | O que deve mostrar |
|---|---|---|---|---|
| KPI 1: Média das temperaturas máximas | Temperatura máxima típica do mês | Média de `temperatura_max` nos dias com dado | °C | O quanto as tardes foram quentes |
| KPI 2: Precipitação total | Chuva acumulada no mês | Soma de `precipitacao` nos dias com dado | mm | Se o mês foi mais seco ou mais chuvoso |
| KPI 3: Dias com chuva | Dias com pelo menos 1 mm de chuva | Contagem de dias com `precipitacao >= 1` | dias (de 30) | Com que frequência a chuva pode afetar atividades externas |

O limite de 1 mm é uma convenção usual para "dia de chuva" e evita contar garoas muito fracas. Dias sem dado serão informados e não entrarão nos cálculos.

# 7. Fonte de dados e ferramentas

- **Fonte:** API histórica da Open-Meteo (<https://open-meteo.com/>), gratuita e sem chave de acesso. Os dados são estimativas de modelos e reanálises para um ponto da grade, e não medições de uma estação instalada na escola.

| Ferramenta | Função no projeto |
|---|---|
| Open-Meteo | Fonte dos dados meteorológicos históricos |
| Python + Requests | Coleta dos dados pela API e preservação do JSON original |
| pandas | Tratamento, padronização e checagens de qualidade |
| DuckDB + SQL | Armazenamento na tabela principal e consultas das perguntas e indicadores |
| Streamlit | Painel com os indicadores e gráficos para o público |
| GitHub | Versionamento do código, documentação e entrega ao professor |

# 8. Critérios de sucesso

O projeto será considerado bem-sucedido se atender aos critérios abaixo. Cada um tem uma forma objetiva de verificação.

| # | Critério | Como será verificado | Etapa em que é verificado |
|---|---|---|---|
| C1 | **Cobertura completa:** os 30 dias do período coletados, com as três variáveis | Contagem de registros na tabela igual a 30, sem dias faltando | AE2 |
| C2 | **Qualidade dos dados:** dados validados antes da carga, sem duplicidades, datas fora do período ou valores impossíveis, e com ausências registradas (nunca trocadas por zero) | Todas as checagens críticas de qualidade aprovadas e registradas em relatório | AE2 |
| C3 | **Reprodutibilidade:** o processo pode ser executado de novo, por outra pessoa, sem gerar registros duplicados | Executar o processo duas vezes e manter 30 registros; README com os passos de execução | AE2 |
| C4 | **Perguntas respondidas:** P1, P2 e P3 respondidas por consultas SQL | Consultas salvas no repositório, com resultado e interpretação | AE2 |
| C5 | **Indicadores calculados:** os três KPIs com definição, unidade e interpretação | Valores dos três KPIs apresentados no relatório | AE2 |
| C6 | **Comunicação clara:** painel Streamlit com três indicadores, dois gráficos, fonte e limitações, em linguagem simples | Painel executando e conferido com o wireframe | Painel |
| C7 | **Utilidade para o público:** a comunidade escolar entende e considera as informações úteis | Na devolutiva, pelo menos 70% dos participantes dão nota 4 ou 5 (escala de 1 a 5) para "fácil de entender" e dizem que as informações são úteis | Devolutiva |

# 9. Etapas e cronograma

| Etapa | Entrega |
|---|---|
| AE1 | Planejamento: problema, público, recorte, perguntas, indicadores e critérios de sucesso; repositório criado |
| AE2-2 | Desenho da solução: dicionário de dados, modelo lógico, plano de qualidade, plano de análise e wireframe |
| AE2 | Implementação: coleta, tratamento, carga no DuckDB, consultas SQL e indicadores |
| Painel | Dashboard em Streamlit |
| Devolutiva | Apresentação à comunidade escolar e coleta de feedback |
| Relatório final | Consolidação dos resultados, da devolutiva e das melhorias |

# 10. Repositório GitHub

Repositório iniciado nesta etapa: <https://github.com/paulovcarvalhojr-coder/observatorio-climatico>, com acesso do professor como colaborador.

Estrutura inicial prevista: `README.md` (objetivo, público e recorte), `requirements.txt`, `.gitignore` (excluindo ambiente virtual, arquivos temporários e `.env`), pasta `dados/` (dados brutos e processados), pasta `src/` (scripts em Python), pasta `sql/` (consultas) e pasta `docs/` (relatórios de cada etapa).

# 11. Cuidados éticos e limitações previstas

- **Dados pessoais:** o projeto usa apenas dados meteorológicos públicos. Na devolutiva, nomes, fotos e opiniões de participantes só serão registrados com autorização, de forma anônima sempre que possível. Nenhuma credencial ou dado sensível será publicado no GitHub.
- **Natureza dos dados:** os valores da Open-Meteo são estimativas para um ponto da grade e podem diferir do que foi sentido na escola. Não serão apresentados como medições de uma estação local.
- **Período curto:** 30 dias não permitem falar em tendência ou mudança climática nem representam outros meses.
- **Histórico não é previsão:** o projeto descreve o que já aconteceu. Para decisões do dia a dia, a escola deve consultar a previsão oficial (INMET e Defesa Civil).

# Declaração de uso de inteligência artificial

Ferramentas de inteligência artificial (Claude, da Anthropic) foram utilizadas como apoio no desenvolvimento do código e na organização e redação dos documentos. A definição do projeto, a execução, a coleta dos resultados, os prints e a revisão final foram realizadas pelo autor.
