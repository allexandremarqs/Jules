import datetime
from .templates import PLAN_TEMPLATES

class PlanGenerator:
    """
    Gera planos personalizados com base em templates e nas entradas do usuário.
    """
    def __init__(self):
        """
        Inicializa o gerador de planos, carregando os templates disponíveis.
        """
        self.templates = PLAN_TEMPLATES

    def get_available_plans(self) -> list[str]:
        """
        Retorna uma lista dos tipos de planos disponíveis.
        """
        return list(self.templates.keys())

    def generate_plan(self, plan_type: str, user_data: dict) -> str:
        """
        Gera um plano formatado com base em um template e nos dados do usuário.

        Args:
            plan_type: A chave do template de plano a ser usado (ex: 'aprender_python').
            user_data: Um dicionário contendo informações do usuário, como 'deadline'.

        Returns:
            Uma string formatada do plano, ou uma mensagem de erro se o tipo for inválido.
        """
        template = self.templates.get(plan_type)
        if not template:
            return f"Desculpe, o tipo de plano '{plan_type}' não foi encontrado."

        deadline = user_data.get('deadline', 'Não especificado')

        plan_title = template['title']

        plan_steps = []
        for i, step in enumerate(template['steps'], 1):
            step_details = (
                f"### Etapa {i}: {step['title']} ({step['duration']})\n"
                f"   - **Descrição:** {step['description']}\n"
            )

            if 'resources' in step and step['resources']:
                step_details += "   - **Recursos Sugeridos:**\n"
                for resource in step['resources']:
                    resource_line = f"     - {resource['title']} ({resource['type']})"
                    if 'url' in resource:
                        resource_line += f" -> {resource['url']}"
                    step_details += resource_line + "\n"
            plan_steps.append(step_details)

        full_plan = (
            f"# {plan_title}\n"
            f"-----------------------------------------\n"
            f"**Prazo Desejado:** {deadline}\n\n"
            f"{''.join(plan_steps)}\n"
            f"**Dica Motivacional:** {template['motivational_tip']}\n"
            f"-----------------------------------------\n"
            f"*Gerado em: {datetime.date.today()}*"
        )

        return full_plan
