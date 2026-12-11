# Observatório Climático Local

Projeto Integrador Extensionista 2 · Prof. Luiz Henrique · Paulo Vitor de Carvalho Junior

## Objetivo e público-alvo

Transformar dados meteorológicos históricos em informações simples para a **comunidade escolar** (estudantes, professores de Educação Física e coordenação) da escola parceira **Escola Professora Ana Cândida de Barros Molina** (São José dos Campos - SP), que precisa planejar atividades ao ar livre considerando calor, variação de temperatura e chuva.

## Fonte, localidade, período e variáveis

- **Fonte:** [API histórica Open-Meteo](https://open-meteo.com/) (estimativas de modelo/reanálise, não estação local)
- **Localidade:** São Paulo - SP (lat. -23.55, long. -46.63)
- **Período:** 01/09/2026 a 30/09/2026 (30 dias consecutivos)
- **Variáveis:** temperatura mínima (°C), temperatura máxima (°C) e precipitação diária (mm)

**Perguntas:** (1) maior temperatura e dia; (2) dias mais chuvosos; (3) dias com maior amplitude térmica.
**Indicadores:** média das máximas (°C), precipitação total (mm), dias com chuva ≥ 1 mm.
A média das máximas (KPI) descreve uma tarde típica do mês; a maior temperatura (P1) é o valor extremo. São medidas diferentes.

## Contexto do período

Setembro de 2026 **não foi um mês típico** em São Paulo:
- Chuva: a Open-Meteo estima 237,8 mm, quase 3 vezes a normal de setembro (83 mm). A estação do INMET no Mirante de Santana mediu 304,6 mm só até 22/09, o setembro mais chuvoso em 83 anos de medição. No mesmo intervalo (01 a 22/09) a Open-Meteo soma 229,2 mm, cerca de 25% a menos: é a diferença entre uma estimativa de modelo para um ponto de grade e a medição de um pluviômetro.
- Calor: de 26 a 30/09 a cidade esteve sob alerta vermelho de onda de calor do INMET. Os únicos 5 dias do mês com máxima ≥ 30 °C são exatamente esses (média das máximas de 31,4 °C, contra 21,6 °C no restante do mês).

## Estágio atual

- [x] Desenho da solução (AE2-2): dicionário, modelo lógico, plano de qualidade, wireframe
- [x] Coleta, tratamento, validação e carga no DuckDB
- [x] Consultas SQL e indicadores
- [x] Painel Streamlit (com contexto do período e destaque dos dias de calor)
- [x] Ajustes da orientação do professor (empates na P1, KPI separado da P1, contexto INMET)
- [x] Devolutiva com a escola parceira em 11/12/2026 (registro em docs/devolutiva.md); legenda de intensidade da chuva adicionada ao painel
- [ ] Relatório final (docs/relatorio-final/)

## Estrutura dos arquivos

```
├── README.md
├── requirements.txt
├── .gitignore
├── dados/
│   ├── brutos/        # resposta original da API em JSON (gerada pela coleta)
│   └── processados/   # CSV tratado, banco DuckDB, relatórios de qualidade e resultados
├── src/
│   ├── config.py      # localidade, período, variáveis e limites de validação
│   ├── coleta.py      # coleta na API e preservação do JSON original
│   ├── banco.py       # tratamento, checagens de qualidade, carga e consultas
│   └── app.py         # painel Streamlit
├── sql/
│   └── consultas.sql  # perguntas analíticas e indicadores
└── docs/
    ├── escopo-1/AE2/    # relatório técnico da implementação
    ├── escopo-1/AE2-2/  # desenho da solução, diagramas, wireframe e issues
    ├── relatorio-final/ # relatório final, issues da etapa final e plano de commits
    ├── devolutiva.md
    └── relatorio_modelo.md
```

## Preparação do ambiente

No Windows, troque `python` por `py`.

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ordem de execução

```bash
python src/coleta.py      # 1. baixa os dados e salva o JSON em dados/brutos/
python src/banco.py       # 2. trata, valida, carrega no DuckDB e roda as consultas
streamlit run src/app.py  # 3. abre o painel no navegador
```

## Banco de dados

O banco `dados/processados/observatorio.duckdb` não vai para o GitHub: ele é recriado com `python src/banco.py`. A tabela `clima_diario` tem chave primária (`cidade_id`, `data`) e a carga usa `INSERT OR REPLACE`, então rodar de novo não duplica registros.

Para consultar direto em Python:

```python
import duckdb
con = duckdb.connect("dados/processados/observatorio.duckdb")
con.sql("SELECT * FROM clima_diario").show()
```

Após `banco.py`, também ficam disponíveis:
- `dados/processados/relatorio_qualidade.md`: resultado das 9 checagens
- `dados/processados/resultados_consultas.md`: respostas e indicadores

Para mudar localidade ou período, edite `src/config.py` e rode os passos de novo.

## Principais limitações

- Dados históricos: descrevem o passado e **não são previsão**.
- Estimativas da Open-Meteo para um ponto da grade, **não medições de estação local**. Em setembro de 2026 a Open-Meteo estimou cerca de 25% menos chuva que o INMET (Mirante de Santana) até 22/09.
- Apenas 30 dias: não permite falar em tendência climática.
- Dias sem dado ficam ausentes (não são tratados como zero).
- A escola parceira fica em São José dos Campos, mas os dados são da cidade de São Paulo: na devolutiva o painel foi avaliado como ferramenta. Para usar com dados da cidade da escola, troque as coordenadas em `src/config.py`.

## Fontes do contexto

- INMET, normal climatológica e acumulado de setembro/2026 no Mirante de Santana (noticiado em [Climatempo, 22/09/2026](https://www.climatempo.com.br/noticia/sudeste/o-ano-em-que-setembro-virou-janeiro-em-sao-paulo)).
- INMET, aviso vermelho de onda de calor de 26/09 (12h) a 30/09/2026 (18h) ([O Tempo, 24/09/2026](https://www.otempo.com.br/tempo/2026/9/24/onda-de-calor-extremo-mantem-sao-paulo-sp-e-mais-18-cidades-sob-alerta-vermelho-do-inmet)).

## Autor

Paulo Vitor de Carvalho Junior. Uso de IA: o Claude (Anthropic) foi usado como apoio no código e na redação dos documentos; definição, execução, resultados e revisão são do autor.
