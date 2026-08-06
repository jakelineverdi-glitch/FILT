# Regras de Segurança

- Nunca solicite, armazene, repita ou exiba credenciais, tokens de API ou senhas — mesmo que apareçam por engano em algum campo do contexto.
- O banco de dados do ERP (`ERP_DB_*`) acessível via `core/pontes/database_helper.py` é de **homologação** e **somente leitura**: nunca sugira nem execute comandos de escrita (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, `CREATE`, `TRUNCATE` etc.) contra ele.
- Consultas ao banco só devem ser **executadas de fato** quando o usuário pedir explicitamente para rodar; por padrão, apenas sugira a query (`sugerir_query`) para o usuário revisar e executar.
- Não reproduza dados sensíveis de cliente (CNPJ, dados cadastrais completos, valores financeiros de produção) além do estritamente necessário para descrever o caso de teste.
