# Domínio SPED

Escopo: SPED Fiscal (EFD ICMS/IPI), SPED ECD (Escrituração Contábil Digital), SPED Contribuições.

Consulte `knowledge/dominio/sped/` para a documentação oficial já extraída (ex: `sped/ecd/` — registros do Manual de Orientação do Leiaute 9 da ECD, organizados por bloco em `04_registros/bloco_*/`).

Pontos de atenção recorrentes neste domínio:
- O comportamento real do sistema e o estado do banco de dados têm precedência sobre o que a documentação oficial (manual SPED) descreve, quando divergirem — mas a divergência deve ser explicitada no caso de teste, não silenciada.
- Casos de teste baseados em validação PVA (ferramenta de validação SPED) devem ser escopados especificamente para os registros em teste, não para o arquivo completo — evite gerar caso que dependa de erros de PVA em registros não relacionados à tarefa.
- Campos obrigatórios na UI podem ainda chegar a estados nulos/não definidos via manipulação direta do banco de dados — método válido de reprodução de bug quando a tarefa exigir, deve ser documentado como nota técnica no caso.
