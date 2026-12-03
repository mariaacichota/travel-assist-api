# DFD e tríade CIA
```mermaid
flowchart TD
 subgraph TB1[TB1 - Cliente externo]
 U[Cliente]
 end
 subgraph TB2[TB2 - Servidor FastAPI]
 A[API REST]
 H[Health]
 T[Autenticação]
 J[Validação JWT]
 P[Previsão placeholder]
 K[Chave secreta]
 A --> H
 A --> T
 A --> J
 J -->|Token válido| P
 J -->|Token inválido: 401| A
 K --> T
 K --> J
 H --> A
 P --> A
 end
 subgraph TB3[TB3 - Persistência lógica]
 D[(SQLite)]
 end
 subgraph TB4[TB4 - Ambiente offline]
 O[(CSV original)] --> E[Notebook EDA] --> C[(CSV tratado)]
 end
 U -->|Credenciais, token, mensagem| A
 A -->|JWT ou JSON| U
 T -->|Consulta| D
 D -->|Usuário e hash| T
 T -->|JWT| A
 J -->|Consulta usuário| D
 D -->|Registro| J
```
A separação do SQLite é lógica, não um isolamento de rede. O ambiente de EDA é independente da API neste TP.

| Componente | Confidencialidade | Integridade | Disponibilidade |
|---|---|---|---|
| Cliente | Credenciais e mensagens | Requisições preservadas | Acesso à API |
| API | Rotas protegidas | Validação de entrada | Health check |
| Autenticação | Hash Argon2 | Verificação de senha | Emissão de token |
| JWT | Chave e token protegidos | Assinatura e expiração | Sessão autenticada |
| SQLite | Acesso restrito ao arquivo | Restrições e consultas parametrizadas | Consultas e backups |
| Previsão | Mensagens protegidas | Validação de schema | Endpoint funcional |
| EDA | Controle de arquivos | Original preservado | Dataset acessível |

HTTPS, rate limiting, auditoria e backups são melhorias futuras, não controles implementados neste TP.
