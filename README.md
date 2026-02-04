# Vacinômetro

Breve: dashboard em Python para visualização de dados de vacinação por município, ano e faixa etária.

Como rodar (local)

- Instale dependências (sugestão):

```bash
python -m pip install -r requirements.txt
```

- Execute o app:

```bash
python Dash.py
```

Estrutura do repositório

- `Dash.py` — entrypoint do dashboard.
- `Imunobiológicos/` — CSVs agregados por ano (ex.: `1994.csv`).
- `Faixa Etária/` — subpastas por vacina com CSVs por ano (ex.: `Faixa Etária/BCG (BCG)/1994.csv`).
- `Imagens/` — imagens usadas no projeto.
- `Resumos/` — arquivos de documentação e notas (moved from repo root).
- `.github/copilot-instructions.md` — instruções para agentes AI.

Recomendações importantes

- Não modifique os CSVs originais em `Faixa Etária/` e `Imunobiológicos/`. Para transformar dados, crie scripts em `scripts/` e salve saídas em `data/processed/`.
- Ao adicionar dependências, atualize `requirements.txt`.

Como contribuir

- Abra uma issue descrevendo a mudança.
- Crie uma branch com nome descritivo e envie PR contra `main`.

Licença

- (adicionar informação de licença se aplicável)
