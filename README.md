# Agregador de Vagas Automatizado com Python 🚀

Este projeto é um script automatizado em Python projetado para consumir dados de emprego em tempo real através da API do Adzuna, tratar as informações estruturadas em JSON, aplicar lógica de paginação e exportar um relatório consolidado e limpo diretamente para uma planilha Excel (.xlsx).

O objetivo principal foi criar uma ferramenta utilitária e praticar conceitos fundamentais de desenvolvimento backend, como consumo de APIs, manipulação de dados com Pandas e tratamento robusto de exceções.

## 🛠️ Tecnologias e Bibliotecas Utilizadas

*   **Python 3** (Linguagem base)
*   **Requests** (Para requisições HTTP e consumo da API)
*   **Pandas** (Para estruturação, modelagem e manipulação dos dados)
*   **Openpyxl** (Engine de integração do Pandas para geração de arquivos Excel)
*   **Python-dotenv** (Para gerenciamento seguro de variáveis de ambiente)

## 📌 Principais Funcionalidades

*   **Paginação Inteligente:** O script realiza loops dinâmicos para ler múltiplas páginas de resultados da API de forma contínua, interrompendo a execução de forma segura assim que os dados chegam ao fim.
*   **Armazenamento em Buffer na Memória:** Os dados brutos de cada página são unificados na memória antes da conversão, evitando leituras/escritas repetitivas e protegendo a integridade dos arquivos gerados.
*   **Tratamento de Exceções Resiliente:** Arquitetura protegida com blocos `try/except` que capturam falhas de conexão (`ConnectionError`), erros HTTP (`HTTPError`) e falhas inesperadas de processamento sem derrubar a aplicação.
*   **Segurança com Variáveis de Ambiente:** Total isolamento de credenciais sensíveis (chaves e IDs privados de acesso à API), impedindo o vazamento acidental de tokens em repositórios públicos.

## 🚀 Como Executar o Projeto

### Pré-requisitos
Antes de começar, você vai precisar ter o **Python 3** instalado em sua máquina e uma conta (gratuita) na [Adzuna](https://developer.adzuna.com/) para obter seu `app_id` e seu `app_key`.

### 1. Clonar o Repositório
```bash
<<<<<<< HEAD
git clone [https://github.com/seu-usuario/nome-do-seu-repositorio.git](https://github.com/seu-usuario/nome-do-seu-repositorio.git)
cd nome-do-seu-repositorio
```

### 2. Instalar as Dependências

```bash
pip install openpyxl pandas requests python-dotenv
```

### 3. Configurar as variáveis de ambiente

Crie um arquivo .env na raiz do projeto e adicione as suas chaves obtidas na API.

```bash
APP_KEY = 'SUA_APP_KEY'
APP_ID = 'SUA_APP_ID'
```

### 4. Rodar o Arquivo

Execute o arquivo geral para iniciar a coleta e gerar os relatórios.

```bash
py arquivo.py
```

Após o término de coleta de dados, serão gerados dois arquivos no seu repo local:

* `dados.json`: Histórico bruto contendo todas as vagas em formato JSON.
* `dados.xlsx`: Planilha final com relatório de todas as vagas contendo Vaga, Empresa, Descrição e URL.

# [Desenvolvido por Luiz Mesquita]
=======
git clone [https://github.com/mesql1/Table-de-vagas.git](https://github.com/mesql1/Table-de-vagas.git)
cd Table-de-vagas
>>>>>>> f555639335009671e6b148ca50b75a3dad6d4e69
