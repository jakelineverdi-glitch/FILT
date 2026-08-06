# Domínio Fiscal

Escopo: NF-e, NFC-e, CT-e, ICMS, IPI, PIS/COFINS e rotinas fiscais em geral (fora do SPED, que tem módulo próprio em `sped.md`).

Consulte `knowledge/dominio/fiscal/` para regras de negócio e documentação de referência já registradas.

Pontos de atenção recorrentes neste domínio:
- Fontes para códigos fiscais: `econeteditora.com.br`, `tributa.net`. Tabelas de código SPED da Receita em formato composto de 9 dígitos podem não estar disponíveis na web aberta — usar autocomplete do PVA ou referência direta quando aplicável.
- Bugs identificados fora do escopo da tarefa atual (ex: ambiguidade de identificação de participante, geração incorreta de item para um modelo de documento) devem ser documentados separadamente e escalados — não incorporados aos casos de teste da tarefa em andamento.
