# TravelAssist API — TP1 ao TP5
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

## TP5 — Memória persistente e ferramentas
O agente TP5 substitui `scripts/travel_agent.py`; o roteiro de três turnos do TP4 foi preservado em `scripts/travel_agent_tp4.py` (execute `python -m scripts.travel_agent_tp4`). O novo agente usa SQLiteSession, `requests` para chamar a API local, entradas Pydantic e duas ferramentas: classificação e consulta de reserva própria. Não cria reservas nem executa transações. O banco `runtime/agent_memory.db` é separado de `travel.db`, e a sessão é derivada do usuário autenticado, ID lógico e modo. Não compartilhe o arquivo; restrinja acesso à pasta runtime. A memória não é criptografada em repouso.

### Execução completa a partir do zero (Windows PowerShell)
1. Na raiz, crie e ative `.venv`, instale requirements e configure `.env` conforme Instalação. Não sobrescreva um `.env` existente. Use Python 3.11 ou 3.12 recomendado; mantenha a versão das bibliotecas do treinamento e da API compatíveis.
2. TP1: `python -m scripts.download_dataset`; `python -m jupyter notebook`; execute `notebooks/tp1_eda.ipynb` e salve as saídas.
3. TP2: execute `notebooks/tp2_eda.ipynb`; revise a documentação de segurança e os testes locais.
4. TP3: execute `notebooks/tp3_regression.ipynb`; consulte `docs/evidence_tp3/` e os documentos de planejamento/auditoria.
5. TP4: execute `notebooks/tp4_classification.ipynb`, confirme `artifacts/intent_classifier.joblib`; crie usuário via `python -m scripts.create_user`. Inicie a API com `python -m uvicorn main:app --host 127.0.0.1 --port 8000`. Confira `/health` e `/docs`; mantenha o terminal aberto. Para reproduzir a conversa TP4 use o script preservado.
6. TP5: em segundo terminal, ative `.venv` e configure `OPENAI_API_KEY`, `OPENAI_MODEL`, `TRAVEL_API_URL=http://127.0.0.1:8000` e opcionalmente `TRAVEL_API_USERNAME`. Use o mesmo usuário nas execuções de memória. A API OpenAI exige chave e faturamento próprios.

```powershell
python -m scripts.travel_agent --session-id memoria01 --mode auto --message "Minha viagem ficticia e para Lisboa. Lembre desse destino."
python -m scripts.travel_agent --session-id memoria01 --mode auto --message "Qual destino mencionei na conversa anterior?"
```
Cada comando é um processo separado. Confira `Histórico antes` e resposta do segundo processo. Troque o ID para controle sem histórico. Para modo interativo, omita `--message` e digite `sair` para fechar. A memória é separada por modo para evitar contaminar comparações.

```powershell
python -m scripts.travel_agent --session-id comparacao01 --mode classify --message "I want to cancel my flight."
python -m scripts.travel_agent --session-id comparacao01 --mode stop --message "I want to cancel my flight."
```
Ambos forçam classificação; apenas `stop` retorna diretamente o resultado da primeira ferramenta. `classify` continua para resposta natural. Para comparar escolha automática e forçada, use uma reserva fictícia própria criada via Swagger (`POST /reservations`, body `destination`), anote o ID real e substitua 1 nos exemplos:
```powershell
python -m scripts.travel_agent --session-id escolha01 --mode auto --message "Consulte o status da minha reserva 1."
python -m scripts.travel_agent --session-id escolha01 --mode forced --message "Consulte o status da minha reserva 1."
```
`forced` força `get_reservation_status` no primeiro passo; `reset_tool_choice=True` permite resposta posterior sem loop. `auto` deixa a escolha ao modelo. O histórico e as saídas reais serão registrados em `docs/evidence_tp5/agent_conversation.txt`. Use somente mensagens fictícias; o modelo remoto recebe contexto e resultados das ferramentas, nunca a senha ou o token de propósito. Revise e sanitize evidências antes de publicar. Para verificar dependências: `python -m pip show openai-agents requests`.

### Organização final
- `app/`: rotas, modelos, schemas, middleware, banco e serviço de classificação.
- `notebooks/`: TP1 EDA, TP2 EDA avançada, TP3 regressão, TP4 classificação.
- `scripts/`: download, cadastro, seed, agente TP4 preservado e agente TP5.
- `data/`, `artifacts/`: dataset e modelo gerados localmente; não estão completos no ZIP.
- `docs/`: documentos e evidências; `runtime/`: memória privada.
- `tests/`, `.github/workflows/`: testes e integração contínua (executar apenas na sua aplicação local).
- `pentest/`: log TP4, [roteiro TP5](pentest/roteiro-tp5.md), [relatório final](pentest/relatorio-final.md), [resposta ao colega](pentest/resposta-colega.md).

### Entrega e limites
EduBot Analytics é o alvo acadêmico do pentest, separado da TravelAssist. Use apenas clone local e escopo escrito; não execute scanners contra Render. Os documentos TP5 são preliminares e não contêm resultados inventados. Preencha evidências reais, relatório recebido e findings confirmados. Não houve execução de agente, testes de segurança ou chamadas externas na preparação deste ZIP; somente revisão estática. Após validar localmente, revise `git status`, adicione arquivos de código e documentação selecionados, faça commit e push no seu repositório; não adicione `.env`, tokens, bancos SQLite ou transcrições não sanitizadas.

Referência SDK: https://openai.github.io/openai-agents-python/agents/ e https://openai.github.io/openai-agents-python/sessions/.
