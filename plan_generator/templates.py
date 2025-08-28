# plan_generator/templates.py

PLAN_TEMPLATES = {
    "aprender_python": {
        "title": "Plano de Estudos para Certificação em Python",
        "steps": [
            {
                "duration": "Semanas 1-2",
                "title": "Conceitos Básicos",
                "description": "Foco em variáveis, tipos de dados, operadores e estruturas de controle (if, for, while).",
                "resources": [
                    {"type": "video", "title": "Curso de Python para Iniciantes", "url": "https://www.youtube.com/watch?v=S9uPNppGsGo"},
                    {"type": "leitura", "title": "Documentação Oficial do Python - Tutorial", "url": "https://docs.python.org/3/tutorial/index.html"}
                ]
            },
            {
                "duration": "Semanas 3-4",
                "title": "Estruturas de Dados",
                "description": "Aprender sobre listas, tuplas, dicionários e sets.",
                "resources": [
                    {"type": "exercicio", "title": "Exercícios de Listas e Dicionários", "url": "https://www.hackerrank.com/domains/python"}
                ]
            },
            {
                "duration": "Semanas 5-6",
                "title": "Funções e Módulos",
                "description": "Entender como criar funções, usar parâmetros e importar módulos.",
                "resources": [
                    {"type": "leitura", "title": "Real Python - Funções", "url": "https://realpython.com/defining-your-own-python-function/"}
                ]
            },
            {
                "duration": "Semanas 7-8",
                "title": "Projeto Prático",
                "description": "Desenvolver um pequeno projeto para aplicar todo o conhecimento adquirido.",
                "resources": [
                    {"type": "ideia", "title": "Calculadora, Jogo da Forca, ou um simples Web Scraper."}
                ]
            }
        ],
        "motivational_tip": "A consistência é a chave para o sucesso na programação. Um pouco todos os dias faz uma grande diferença!"
    },
    "perder_peso": {
        "title": "Plano de Fitness para Perda de Peso",
        "steps": [
            {
                "duration": "Mês 1",
                "title": "Fundação e Consistência",
                "description": "Foco em criar o hábito de se exercitar 3-4 vezes por semana e fazer escolhas alimentares mais saudáveis.",
                "resources": [
                    {"type": "atividade", "title": "Caminhada ou corrida leve (30 min)"},
                    {"type": "nutricao", "title": "Aumentar consumo de água e vegetais"}
                ]
            }
        ],
        "motivational_tip": "Cuide do seu corpo. É o único lugar que você tem para viver."
    }
}
