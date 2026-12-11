# GitHub: conferir .gitignore, criar issues e fazer commits por etapa

Tudo aqui é feito por você, no seu computador (PowerShell, dentro da pasta do projeto).

## 1. Conferir se o .gitignore está no GitHub

```powershell
git ls-files .gitignore        # se aparecer ".gitignore", ele está versionado
git status                     # .venv e *.duckdb NÃO podem aparecer na lista
```

Depois abra https://github.com/paulovcarvalhojr-coder/observatorio-climatico e veja se `.gitignore` aparece na lista de arquivos.
Se não aparecer (comum quando se envia pelo navegador, que esconde arquivos começando com ponto):

```powershell
git add .gitignore
git commit -m "chore: adiciona .gitignore (ambiente virtual, .env e banco gerado)"
git push
```

Se `.venv` ou `observatorio.duckdb` já tinham ido para o GitHub, tire-os do repositório (os arquivos continuam no seu PC):

```powershell
git rm -r --cached .venv dados/processados/observatorio.duckdb
git commit -m "chore: remove do repositório arquivos ignorados"
git push
```

## 2. Criar as issues

No GitHub: aba **Issues** → **New issue**. Crie primeiro as 7 da AE2-2 (texto em `docs/escopo-1/AE2-2/issues.md`) e feche cada uma com um comentário dizendo qual arquivo a resolveu, porque esse trabalho já está pronto. Depois crie estas, da etapa final (anote o número que o GitHub der a cada uma):

**8. Tratar empates na P1 e separar a P1 do KPI de média**
Trocar `LIMIT 1` por comparação com `MAX()` na P1 (e `RANK()` em P2 e P3), tirar a amplitude média da consulta de KPIs e deixar claro no painel que média das máximas ≠ dia mais quente.
Concluída quando: um teste com dois dias empatados mostra os dois.

**9. Contextualizar setembro/2026 com a normal e o INMET**
Aviso no painel e no relatório: 237,8 mm (Open-Meteo) ≈ 2,9 vezes a normal de 83 mm; INMET mediu 304,6 mm até 22/09; explicar a diferença modelo × estação.
Concluída quando: o painel mostra o aviso e o relatório tem a seção de contexto.

**10. Destacar os dias de calor de 26 a 30/09 (alerta vermelho do INMET)**
Consulta `dias_quentes` (máxima ≥ 30 °C) e quadro no painel.
Concluída quando: o painel lista os 5 dias.

**11. Atualizar README (nome, escola parceira, contexto)**
Concluída quando: não há mais "[sobrenome]" nem "[NOME DA ESCOLA]" no README.

**12. Realizar e registrar a devolutiva com a escola**
Roteiro em `docs/devolutiva.md`. Registrar notas, sugestões e o que mudou.
Concluída quando: o registro está preenchido e as evidências estão em `docs/evidencias/`.

**13. Entregar o Relatório Final**
Concluída quando: `docs/relatorio-final/Relatorio_Final.docx` está completo, com prints, e exportado em PDF.

## 3. Commits por etapa

Copie os arquivos atualizados para a sua pasta do projeto. Faça um commit por etapa, nesta ordem.
Troque `#8`, `#9`… pelos números reais das issues. Escrever `closes #N` fecha a issue sozinho no push.

```powershell
# Etapa 1: consultas
git add sql/consultas.sql
git commit -m "fix: P1 trata empates e KPI de média separado da P1 (closes #8)"

# Etapa 2: painel
git add src/app.py
git commit -m "feat: painel com contexto INMET e dias de calor de 26 a 30/09 (closes #9, closes #10)"

# Etapa 3: README
git add README.md
git commit -m "docs: README com autor, escola parceira e contexto do período (closes #11)"

# Etapa 4: roteiro da devolutiva (antes do encontro)
git add docs/devolutiva.md
git commit -m "docs: roteiro de perguntas da devolutiva"

# Etapa 5: registro da devolutiva (depois do encontro)
git add docs/devolutiva.md docs/evidencias
git commit -m "docs: registro da devolutiva com a escola (closes #12)"

# Etapa 6: relatório final
git add docs/relatorio-final
git commit -m "docs: relatório final (closes #13)"

git push
```

Antes do commit 2, rode tudo de novo para conferir:

```powershell
.venv\Scripts\activate
py src/banco.py
streamlit run src/app.py
```
