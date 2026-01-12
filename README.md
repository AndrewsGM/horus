# Horus Monitor - Sistema de Monitoramento de ERPs Access

## 🎯 Finalidade
O **Horus Monitor** é um agente desktop local desenvolvido para solucionar a falta de suporte e a instabilidade de sistemas legados baseados em Microsoft Access (ERP/PDV). Ele atua como um "vigia" proativo, detectando falhas antes mesmo do usuário acionar o suporte, abrindo chamados automaticamente no CRM Blip.

## 🚀 Funcionalidades
- **Detecção de Erros ODBC**: Monitoramento em tempo real de alertas de banco de dados do Access.
- **Monitor de Timeout PDV**: Identifica quando uma venda no PDV excede 60 segundos sem finalização.
- **Monitor de Acesso Remoto**: Detecta falhas de conexão ODBC ou RDP.
- **Integração Blip CRM**: Abertura automática de tickets via API com logs e capturas de erro.
- **IA Local (Ollama + Llama3)**: Analisa logs ocultos para sugerir reparos automáticos sem enviar dados para a nuvem.

## 🛠 Tecnologias
- **Linguagem**: Python 3.10+
- **Bibliotecas Core**:
  - `pywin32`: Interação com a API do Windows (GUI/Windows).
  - `psutil`: Monitoramento de processos e recursos do sistema.
  - `watchdog`: Observação de mudanças em arquivos de log.
  - `langchain`: Orquestração da IA local.
- **IA**: Ollama (Rodando Llama3 localmente).
- **Banco de Dados**: SQLite (Histórico local).
- **Interface**: Tkinter (System Tray / Dashboard Simples).
- **Containerização**: Docker (Ambiente de Desenvolvimento) e Kubernetes (Orquestração de serviços de suporte).
- **Distribuição**: PyInstaller (Geração de .exe).

## 💻 Para Desenvolvedores (GitHub)

### Pré-requisitos
- Python 3.10
- Docker Desktop
- Ollama (Instalado e com modelo Llama3 baixado: `ollama run llama3`)

### Rodando via Docker
Para garantir que o ambiente de desenvolvimento seja consistente:
```bash
docker-compose up --build
```
> **Nota**: Para monitorar o Windows GUI real, o binário final deve ser executado nativamente no host Windows. O Docker é usado para unificar dependências de bibliotecas e build.

### Instalação Manual
1. Clone o repositório.
2. Crie um ambiente virtual: `python -m venv venv`
3. Ative o venv: `.\venv\Scripts\activate`
4. Instale as dependências: `pip install -r requirements.txt`
5. Execute: `python main.py`

## 🏗 Arquitetura e Estrutura

O sistema segue os princípios de **Clean Architecture** e **Event-Driven Design**.

### Estrutura de Pastas
```text
Horussoft/
├── ai/                # Módulo de análise com IA (Ollama/LangChain)
├── data/              # Camada de persistência (SQLite)
├── integrations/      # Clientes de APIs externas (Blip CRM)
├── monitors/          # Especialistas em monitoramento (ODBC, PDV, Network, Logs)
├── ui/                # Interface de usuário e System Tray
├── .env.example       # Exemplo de variáveis de ambiente
├── Dockerfile         # Configuração Docker para build
├── docker-compose.yml # Orquestração do ambiente de dev
├── build.py           # Script de automação de build
├── main.py            # Ponto de entrada da aplicação
└── requirements.txt   # Dependências do projeto
```

### Diagrama de Arquitetura

```mermaid
graph TD
    subgraph "Computador do Cliente (Windows)"
        A[Monitor Central] --> B[ODBC Window Monitor]
        A --> C[PDV Process Monitor]
        A --> D[Network Monitor]
        A --> E[Log Watcher]
        
        B & C & D & E --> F[Event Dispatcher]
        
        F --> G[Local SQLite DB]
        F --> H[AI Analyzer - Ollama/LangChain]
        
        H --> I[Blip CRM Integration]
    end

    subgraph "External"
        I --> J[Blip CRM API]
    end

    subgraph "Dev Environment (Docker)"
        K[Dockerized Environment] --> L[Build Tools / PyInstaller]
    end
```

## 🛡 Segurança e Privacidade
Toda a análise de dados é feita **offline** via Ollama. Nenhum dado de notas fiscais ou clientes sai do computador, exceto as informações necessárias para abertura do ticket no Blip.
