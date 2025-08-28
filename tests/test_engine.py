# tests/test_engine.py
import unittest
import sys
import os

# Adiciona o diretório raiz ao path para encontrar o módulo plan_generator
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from plan_generator.engine import PlanGenerator

class TestPlanGenerator(unittest.TestCase):
    """
    Testes para a classe PlanGenerator.
    """

    def setUp(self):
        """
        Configura o ambiente de teste antes de cada teste.
        """
        self.generator = PlanGenerator()
        self.user_data = {"deadline": "3 meses"}

    def test_initialization(self):
        """
        Testa se o PlanGenerator é inicializado corretamente.
        """
        self.assertIsNotNone(self.generator)
        self.assertTrue(len(self.generator.templates) > 0)

    def test_get_available_plans(self):
        """
        Testa se a lista de planos disponíveis é retornada corretamente.
        """
        available_plans = self.generator.get_available_plans()
        self.assertIn("aprender_python", available_plans)
        self.assertIn("perder_peso", available_plans)

    def test_generate_valid_plan(self):
        """
        Testa a geração de um plano com um tipo válido.
        """
        plan = self.generator.generate_plan("aprender_python", self.user_data)
        self.assertIn("Plano de Estudos para Certificação em Python", plan)
        self.assertIn("Conceitos Básicos", plan)
        self.assertIn("Projeto Prático", plan)

    def test_generate_invalid_plan(self):
        """
        Testa a geração de um plano com um tipo inválido.
        """
        plan = self.generator.generate_plan("aprender_danca", self.user_data)
        self.assertEqual(plan, "Desculpe, o tipo de plano 'aprender_danca' não foi encontrado.")

    def test_plan_includes_user_data(self):
        """
        Testa se os dados do usuário (prazo) são incluídos no plano gerado.
        """
        plan = self.generator.generate_plan("perder_peso", self.user_data)
        self.assertIn("**Prazo Desejado:** 3 meses", plan)

if __name__ == '__main__':
    unittest.main()
