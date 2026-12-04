# Auditoria final — TP3
Status de verificação: pendente de execução local. Nenhum finding ZAP real foi fornecido.

| Controle | Status | Evidência a anexar |
|---|---|---|
| JWT ausente, inválido, expirado | Implementado; pendente | pytest |
| Ownership de reservas | Implementado; pendente | pytest e Swagger |
| Campos extras e limites | Implementado; pendente | pytest |
| Rate limiting | Implementado; pendente | pytest, HTTP 429 |
| SQLModel parametrizado | Implementado; pendente | revisão e testes |
| Headers e CORS | Implementado; pendente | HTTP e pytest |
| OpenAPI | Documentação implementada; pendente | /docs e /openapi.json |
| Findings Medium/High | Não avaliados | relatório ZAP anterior e novo |
| HTTPS e CSP da documentação | Risco local a avaliar | decisão registrada após ZAP |
| Dados de teste | Script disponível; pendente | duas contas e reservas fictícias |
| CI | Workflow criado; pendente | execução GitHub Actions |

Execute o ZAP em modo Safe, Manual Explore em http://127.0.0.1:8000/docs, navegue pelas rotas públicas e autenticadas e aguarde a fila passiva zerar. Exporte para docs/zap_report_tp3.html. Compare com TP2. Para cada Medium/High registre nome, URL, evidência sanitizada, impacto, correção, resultado do reteste e status resolvido/aceito com justificativa. Não considere resolvido sem reteste. Não publique tokens ou senhas. O alvo está pronto somente após validar todos os itens e confirmar escopo autorizado.
