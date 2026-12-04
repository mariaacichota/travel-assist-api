# TravelAssist API — TP4
Sistema de atendimento inteligente no contexto de turismo e reservas. O endpoint /classify utiliza o modelo treinado localmente; /predict permanece como compatibilidade dos TPs anteriores.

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

## Dataset e segurança
Veja [dataset](docs/dataset.md) e [DFD/CIA](docs/dfd.md). O dataset Bitext Travel possui 31.658 registros informados pela fonte, licença CDLA-Sharing 1.0. Os CSVs precisam ser baixados/gerados antes da publicação. A API é destinada a desenvolvimento local; não exponha HTTP sem TLS na internet.

## TP2 — Segurança e EDA avançada
Atualize as dependências: `python -m pip install -r requirements.txt`. Execute `python -m pytest tests/ -q`. O notebook cumulativo é `notebooks/tp2_eda.ipynb`. Consulte `docs/eda_tp2.md` e `docs/zap_findings.md`.

Novas rotas autenticadas: POST /reservations (body destination) e GET /reservations/{reservation_id}. O proprietário é obtido do JWT, nunca do body. O recurso de outro usuário retorna 404. O login permite cinco requisições por IP em janela móvel de 60 segundos; a sexta retorna 429. O estado fica em memória, para um único processo local. Em produção use armazenamento compartilhado, proxy confiável e limites por conta. CORS permite localhost:3000 e localhost:4200. HSTS exige HTTPS para efeito real. ENABLE_DOCS=false desativa Swagger/ReDoc/OpenAPI em produção. A documentação local tem CSP específica para os assets do Swagger.

A tabela users mantém o esquema original; a tabela reservations é criada na inicialização. Faça backup do banco antes de atualizar. Os testes usam SQLite em memória e não precisam de dados reais. O modelo ML permanece placeholder.

## TP3
Execute `notebooks/tp3_regression.ipynb` após TP1. O notebook exporta métricas, distribuição e gráficos para `docs/evidence_tp3/`. Execute `python -m pytest tests/ -v` e `python -m scripts.seed_test_data`. Consulte `docs/auditoria_tp3.md`, `docs/pergunta_classificacao.md` e `docs/planejamento_t2.md`. O workflow `.github/workflows/security-tests.yml` executa testes em push e pull request. No GitHub, configure Settings > Rules > Rulesets (ou Branches > Branch protection) para exigir pull request e o check `security-tests` na main, sem bypass; o YAML sozinho não impede merge. As evidências locais e autorização do adversário ainda precisam ser preenchidas.

## TP4
Execute `notebooks/tp4_classification.ipynb` com o dataset tratado. O modelo será salvo em `artifacts/intent_classifier.joblib`; reinicie a API após treinar. Registre as versões do ambiente e use as mesmas na API. POST /classify recebe `{"text":"I want to cancel my flight"}` e exige Bearer JWT. Sem modelo, retorna 503. Execute `python -m pytest tests/ -v`. Configure OPENAI_API_KEY, OPENAI_MODEL e TRAVEL_API_URL no .env e execute `python -m scripts.travel_agent` com credenciais da própria TravelAssist. O agente usa chamadas pagas à API OpenAI; a conversa real será salva em docs/evidence_tp4/agent_conversation.txt. Log adversarial: pentest/log_parcial_tp4.md (pendente de execução autorizada). Nunca publique credenciais ou tokens.

A avaliação de segurança deste pacote é restrita ao ambiente local. O endereço EduBot é apenas contextual. A conversa demonstrativa usa três turnos em inglês: reservar, alterar e cancelar voo; as respostas reais serão gravadas somente após execução.
