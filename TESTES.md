# Registro de Testes Manuais — CRUD de Chamados (Swagger UI)

Testes executados pela interface Swagger UI (`/apidocs/`) com o servidor recém-iniciado.

## Cenários Executados

### 1. Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio (`[]`).
- **Status e resultado observados:** HTTP `200` — resposta `[]`.
- **Resultado:** Sucesso.

### 2. Cadastrar dois chamados diferentes
- **Operação executada:** `POST /chamados` (duas requisições)
- **JSON enviado (Chamado 1):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **JSON enviado (Chamado 2):**
```json
{
  "titulo": "Monitor não liga",
  "descricao": "Sem sinal de vídeo na bancada 3.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `201` em ambos, com IDs distintos e status inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201` em ambos. Retornados os chamados com `id: 1` e `id: 2`, ambos com `"status": "aberto"`.
- **Resultado:** Sucesso.

### 3. Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com os dois registros cadastrados.
- **Status e resultado observados:** HTTP `200` — array JSON contendo os chamados de `id: 1` e `id: 2`.
- **Resultado:** Sucesso.

### 4. Consultar cada chamado pelo ID
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes a cada ID.
- **Status e resultado observados:** HTTP `200` em ambas as consultas, retornando exatamente os dados do chamado `1` e do chamado `2`.
- **Resultado:** Sucesso.

### 5. Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão (atualizado)",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados.
- **Status e resultado observados:** HTTP `200` — retornado o chamado com `id: 1` e todos os campos atualizados.
- **Resultado:** Sucesso.

### 6. Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** Primeiro chamado atualizado e segundo preservado.
- **Status e resultado observados:** HTTP `200` em ambos. O chamado `1` manteve os dados atualizados (`status: "em_andamento"`, `prioridade: "alta"`) e o chamado `2` permaneceu inalterado.
- **Resultado:** Sucesso.

### 7. Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo.
- **Status e resultado observados:** HTTP `204` — resposta sem corpo.
- **Resultado:** Sucesso.

### 8. Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` — `{"mensagem": "Chamado não encontrado"}`.
- **Resultado:** Sucesso.

### 9. Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado.
- **Status e resultado observados:** HTTP `200` — array JSON contendo apenas o chamado `id: 2`.
- **Resultado:** Sucesso.

### 10. Atualizar e excluir um ID inexistente
- **Operação executada:** `PUT /chamados/999` e `DELETE /chamados/999`
- **JSON enviado no `PUT /chamados/999`:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de atualização em ID inexistente.",
  "solicitante": "Ana",
  "status": "aberto",
  "prioridade": "baixa"
}
```
- **Resultado esperado:** HTTP `404` em ambas as operações, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404` com `{"mensagem": "Chamado não encontrado"}` em ambas as operações. O chamado `id: 2` permaneceu inalterado.
- **Resultado:** Sucesso.