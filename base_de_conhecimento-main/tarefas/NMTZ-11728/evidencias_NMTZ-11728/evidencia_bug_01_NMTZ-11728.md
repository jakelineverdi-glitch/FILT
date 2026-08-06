# Evidência — Bug 01 (NMTZ-11728)

Indicador de Movimento "Sem movimento" não suprime os registros de dados dos blocos.

Arquivos comparados (mesma empresa/período, 05/2026):

- [evidencia_caso_01_caso_02_bug_01_NMTZ-11728_sped_com_movimento_pos_correcao.txt](evidencia_caso_01_caso_02_bug_01_NMTZ-11728_sped_com_movimento_pos_correcao.txt) — gerado com
  "Indicador de Movimento" = 0 - Com movimento
- [evidencia_bug_01_NMTZ-11728_sped_sem_movimento_pos_correcao.txt](evidencia_bug_01_NMTZ-11728_sped_sem_movimento_pos_correcao.txt) — gerado com
  "Indicador de Movimento" = 1 - Sem movimento

## Diferença encontrada

A única diferença entre os dois arquivos são os 4 campos de indicador de movimento de bloco:

| Linha | Campo | Com movimento | Sem movimento |
|---|---|---|---|
| 2 | `0001` (indicador do Bloco 0) | `0` | `1` |
| 84 | `C001` (indicador do Bloco C) | `0` | `1` |
| 255 | `1001` (indicador do Bloco 1) | `0` | `1` |
| 258 | `9001` (indicador do Bloco 9) | `0` | `1` |

Todos os registros C100, C170, C190 permanecem idênticos nos dois arquivos, incluindo as
contagens do Bloco 9 (`9900`) — nenhum registro foi suprimido na versão "Sem movimento".
