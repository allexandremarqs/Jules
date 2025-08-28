# Gerador de Planos Personalizados

## Descrição

Este é um sistema de linha de comando (CLI) para gerar planos personalizados para diversos objetivos, como estudos, fitness, produtividade, etc. O sistema utiliza uma arquitetura baseada em templates para criar planos detalhados e adaptáveis de forma rápida e intuitiva.

Este projeto foi desenvolvido por Jules, um assistente de IA.

## Funcionalidades

- **Geração de Planos Baseada em Templates:** Cria planos detalhados a partir de modelos pré-definidos.
- **Interface de Linha de Comando Interativa:** Guia o usuário através do processo de seleção e personalização do plano.
- **Estrutura Escalável:** Facilmente expansível com novos templates de planos sem a necessidade de alterar a lógica principal.
- **Testado Unitariamente:** A lógica principal do gerador de planos é coberta por testes unitários para garantir a confiabilidade.

## Como Executar

Para executar o gerador de planos, siga os passos abaixo. Você precisa ter o Python 3 instalado.

1.  **Clone o repositório (se aplicável) ou tenha os arquivos em um diretório.**

2.  **Navegue até o diretório raiz do projeto.**

3.  **Execute o script principal:**
    ```bash
    python3 main.py
    ```

4.  **Siga as instruções no terminal:**
    - O programa irá apresentar uma lista de planos disponíveis.
    - Escolha o número correspondente ao plano desejado.
    - Forneça as informações adicionais solicitadas (como o prazo).
    - O plano personalizado será exibido no terminal.

## Estrutura do Projeto

```
.
├── main.py                 # Ponto de entrada da aplicação (CLI)
├── plan_generator/         # Pacote principal do gerador de planos
│   ├── __init__.py
│   ├── engine.py           # Contém a lógica do PlanGenerator
│   └── templates.py        # Armazena os templates de planos
├── tests/                  # Contém os testes unitários
│   ├── __init__.py
│   └── test_engine.py      # Testes para o PlanGenerator
└── README.md               # Esta documentação
```
