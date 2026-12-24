## A.E.G.I.S. — Autonomous Engine for Guidance, Intelligence & Security

Assistente virtual pessoal via terminal desenvolvida em Python, inspirada nos sistemas de inteligência artificial do universo Marvel e em automação de desktop.

## Funcionalidades (v1.0)
- **Interação em tempo real:** Reconhecimento de comandos de voz/texto com respostas personalizadas.
- **Gerenciamento de Tarefas (CRUD):** Adicionar, listar e remover tarefas com persistência local em arquivo (`tarefas.txt`).
- **Automação de Sistema:** Abertura inteligente de aplicativos locais (Calculadora, Bloco de Notas, Spotify, Discord, Opera, Roblox) com *fallback* automático para a versão web.
- **Navegação Rápida & Utilidades:** Acesso direto a sites e consulta de data e hora do sistema.

## Tecnologias Utilizadas
- **Python 3** (Bibliotecas nativas: `os`, `subprocess`, `glob`, `shutil`, `webbrowser`, `datetime`)

## Como executar
1. Clone este repositório:
   `git clone https://github.com`
2. Acesse a pasta e execute o arquivo principal:
   `py main.py`

## Próximos Passos 
- [ ] Integração com reconhecimento e síntese de voz
- [ ] Conexão com API de LLM para conversação natural
- [ ] Módulos de monitoramento de rede e segurança
