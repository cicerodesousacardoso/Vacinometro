# Instruções para agentes de código (Copilot / AI)

Resumo rápido
- Este repositório contém um dashboard em Python (`Dash.py`) que consome conjuntos de dados CSV organizados por vacina e ano.
- Dados principais: diretório `Faixa Etária/` (subpastas por vacina, ex.: `Faixa Etária/BCG (BCG)/1994.csv`) e `Imunobiológicos/` (CSV por ano). Imagens em `Imagens/`.

Objetivo do agente
- Ajudar com desenvolvimento (scripts, correções, refatorações) sem alterar dados brutos sem permissão.

Arquitetura e pontos de entrada
- Entrypoint principal: `Dash.py` — provavelmente inicializa a visualização/serviço. Antes de fazer mudanças grandes, execute `python Dash.py` localmente para validar comportamento.
- Dados: cada vacina tem uma pasta com arquivos `YYYY.csv` e há também uma coleção `Imunobiológicos/YYYY.csv` com dados agregados por ano.

Padrões e convenções observáveis
- Nome de arquivo de dados: sempre `YYYY.csv` (ex.: 1994.csv). Use caminhos relativos a partir da raiz do repositório.
- Não modificar arquivos CSV originais. Para transformações, adicionar scripts em `scripts/` ou `tools/` (crie a pasta se não existir).
- Uso provável de bibliotecas de ciência de dados (pandas) e frameworks de dashboard (dash/plotly). Importações e manipulações devem ser explícitas e testáveis.

Recomendações práticas ao gerar código
- Carregamento de exemplo: `df = pandas.read_csv("Imunobiológicos/1994.csv")` — use `pathlib.Path` para manipular caminhos portavelmente.
- Para adicionar processamento de dados, crie `scripts/prepare_data.py` que produza artefatos em `data/processed/` e inclua um pequeno README no mesmo diretório explicando formato de saída.
- Ao adicionar novas dependências, inclua `requirements.txt` com versões mínimas (ex.: `pandas>=1.4`, `dash>=2.0`).

Testes e validação
- Não há suíte de testes (detectada). Se adicionar código não-trivial, inclua testes em `tests/` usando `pytest` e um `requirements-dev.txt` ou seção no `requirements.txt`.

Boas práticas específicas deste projeto
- Evite editar os arquivos em `Faixa Etária/` e `Imunobiológicos/` diretamente. Crie cópias processadas em `data/processed/`.
- Mantenha scripts pequenos e idempotentes; nomeie funções públicas com verbos (`load_imunobiologicos()`, `aggregate_by_age()`).
- Documente qualquer transformação importante diretamente no script e atualize o arquivo `README.md` se adicionar uma etapa de build/ETL.

Exemplos rápidos
- Ler um CSV por ano:

  import pandas as pd
  df = pd.read_csv('Imunobiológicos/1994.csv')

- Estrutura sugerida para scripts de dados:

  scripts/
    prepare_data.py    # funções: discover_files(), load(), normalize(), save_processed()

O que evitar
- Não reescrever os CSVs originais em massa. Não renomeie arquivos de dados existentes sem confirmação.

Onde procurar para compreender mais
- Veja o arquivo de entrada do app: [Dash.py](Dash.py)
- Exemplos de dados: [Faixa Etária/BCG (BCG)/1994.csv](Faixa%20Etária/BCG%20(BCG)/1994.csv) e [Imunobiológicos/1994.csv](Imunobiológicos/1994.csv)

Se houver arquivos de instrução pré-existentes
- Não foram localizados arquivos de agente padrão (`.github/copilot-instructions.md`, `AGENT.md`, etc.). Se você já tiver um conteúdo preferido, eu mesclo mantendo exemplos e links locais.

Próximo passo
- Se quiser, atualizo o `README.md` com um mini-guia de execução (`python Dash.py`) e um exemplo `requirements.txt`.

-- Fim
