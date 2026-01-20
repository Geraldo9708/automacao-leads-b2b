# Automação de Mensageria B2B (Python + Supabase)

## Visão Geral
Este projeto foi desenvolvido para automatizar o fluxo de captação e notificação de leads. A solução integra um banco de dados relacional na nuvem com um serviço de mensageria, garantindo escalabilidade e confiabilidade.

## Estratégia de Desenvolvimento
Um dos pilares deste projeto foi a eliminação de tarefas manuais e repetitivas. Em vez de preencher planilhas ou cadastros um a um, foi desenvolvido um script de geração de dados em Python utilizando a biblioteca Pandas. Isso permitiu:
* Gerar massa de testes com 22 registros de forma instantânea.
* Padronizar o formato dos dados antes da ingestão.
* Simular um cenário real de alta volumetria.

## Arquitetura Técnica
* **Persistência:** Supabase (PostgreSQL) utilizado para armazenamento centralizado dos leads.
* **Segurança:** Implementação de autenticação via Client-Token e proteção de credenciais com variáveis de ambiente (.env).
* **Estabilidade:** Controle de fluxo de disparos (Delay) para conformidade com as diretrizes da API de mensageria.

## Como utilizar
1. Instale as dependências: `pip install -r requirements.txt`
2. Execute `python gerar_excel.py` para criar a base de dados.
3. Execute `python importar_leads.py` para subir os dados ao Supabase.
4. Execute `python main.py` para iniciar o envio das mensagens.