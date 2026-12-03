# TravelAssist API — TP1
Sistema de atendimento inteligente no contexto de turismo e reservas. Nesta etapa, a classificação é um placeholder.

## Instalação (PowerShell, Python 3.10+)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```
Copie a chave gerada para SECRET_KEY no `.env`. Não versione esse arquivo.
```powershell
python -m scripts.download_dataset
python -m scripts.create_user
uvicorn main:app --reload
```
Swagger: http://localhost:8000/docs. GET /health deve retornar 200 sem token; POST /auth/token recebe credenciais em formulário OAuth2; POST /predict deve retornar 401 sem token e 200 com JWT válido e mensagem não vazia.

## EDA
Execute `python -m jupyter notebook` na raiz e abra `notebooks/tp1_eda.ipynb`. Execute todas as células. O CSV tratado será exportado para data/.

## Estrutura
`app/core` configura segurança; `app/database` conecta SQLite; `app/models` contém entidades; `app/schemas` valida dados; `app/routes` contém endpoints; `scripts` contém utilitários; `notebooks` contém EDA; `data` contém dados; `docs` contém documentação; `main.py` inicia a API.


```bash
travel-assist-api/
├── app/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── security.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── connection.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── prediction.py
│   └── routes/
│       ├── __init__.py
│       ├── auth.py
│       ├── health.py
│       └── prediction.py
├── data/
│   └── README.md
├── notebooks/
│   └── tp1_eda.ipynb
├── docs/
│   ├── dataset.md
│   └── dfd.md
├── scripts/
│   ├── __init__.py
│   ├── create_user.py
│   └── download_dataset.py
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

## Dataset e segurança
Veja [dataset](docs/dataset.md) e [DFD/CIA](docs/dfd.md). O dataset Bitext Travel possui 31.658 registros informados pela fonte, licença CDLA-Sharing 1.0. Os CSVs precisam ser baixados/gerados antes da publicação. A API é destinada a desenvolvimento local; não exponha HTTP sem TLS na internet.
