# 🖥️ Identificador de Hardware em Python

Este projeto é uma ferramenta simples e eficiente para processar listas de componentes de hardware. Ele lê dados de um arquivo externo (JSON), identifica o tipo de componente e exibe informações formatadas no terminal.

##  Funcionalidades
- **Leitura de JSON:** Integração com arquivos de dados externos.
- **Identificação Inteligente:** Lógica para diferenciar tipos de componentes (CPUs, GPUs, etc).
- **Tratamento de Erros:** Sistema de segurança para evitar travamentos caso o arquivo não seja encontrado.
- **Filtros Personalizados:** Uso de métodos como `.get()` e `.lower()` para garantir que a busca funcione independente de erros de digitação no banco de dados.

##  Tecnologias e Conceitos
- **Python 3**
- **Módulo `json`** (Manipulação de dados)
- **Git & GitHub** (Versionamento e uso de `.gitignore`)
- **Abstração de Lógica** (Migração de conceitos de C para Python)

##  Estrutura de Arquivos
* `main.py`: Código fonte principal.
* `hardware.json`: Banco de dados dos componentes.
* `.gitignore`: Filtro de segurança para arquivos desnecessários.
