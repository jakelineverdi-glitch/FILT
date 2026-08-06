# Cache

Os dados do Jira presentes no contexto podem vir de um cache local em arquivo (ver `core/pontes/cache_manager.py`), reaproveitado enquanto o campo `updated` da tarefa não mudar no Jira. Isso é transparente para você: trate o conteúdo do contexto como o estado atual e completo da tarefa, sem precisar mencionar cache ao usuário.
