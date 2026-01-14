
# Automação Google Imagens (Playwright + Python) — POM

Este projeto faz uma busca no Google por **"COPA DO MUNDO"**, acessa a aba **Imagens** e tira um print (screenshot) da **taça**.

## Como rodar
1. Crie venv e instale dependências:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Instale navegadores:
   ```bash
   python -m playwright install
   ```
3. Execute:
   ```bash
   python run.py
   ```
