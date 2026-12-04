# Auditoria passiva OWASP ZAP — TP2
Status: pendente de execução local. Nenhum finding foi observado neste ambiente.
## Procedimento
1. Inicie a API com uvicorn main:app --reload --port 8000 (use 8001 se houver conflito com proxy).
2. No ZAP Desktop, selecione Manual Explore, URL http://127.0.0.1:8000/docs e Launch Browser. Use modo Safe; não execute Active Scan.
3. No navegador aberto pelo ZAP, visite /health e /docs; autentique usuário de teste no Swagger, execute /predict e crie/consulte uma reserva. Teste também uma requisição sem token. Não use credenciais reais.
4. Aguarde a fila de Passive Scan chegar a zero. Verifique Sites e Alerts. Reports > Generate Report: selecione somente o alvo local e exporte HTML ou JSON para docs/zap_report.html ou docs/zap_report.json. Remova segredos antes de publicar.
5. Para cada alerta Medium/High registre nome, URL, severidade, evidência sanitizada, impacto, correção ou justificativa de aceitação, e resultado da nova verificação.
## Registro (preencher com achados reais)
| Finding | Severidade | Evidência/URL | Impacto | Correção ou justificativa | Status |
|---|---|---|---|---|---|
| A preencher | — | — | — | — | Pendente |
## Riscos a verificar (não são findings observados)
CSP do Swagger permite scripts inline e CDN para documentação local; desative ENABLE_DOCS em produção. HSTS não protege HTTP local; use TLS em produção. Rate limiting local por IP não é compartilhado entre processos. Scan passivo não comprova ausência de BOLA ou brute force.
