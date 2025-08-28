# main.py

from plan_generator.engine import PlanGenerator

def main():
    """
    Função principal para executar a interface de linha de comando.
    """
    generator = PlanGenerator()
    available_plans = generator.get_available_plans()

    print("Bem-vindo ao Gerador de Planos Personalizados! 😊")
    print("Sou o Jules, seu assistente de planejamento digital.")
    print("\nPosso ajudar você a criar um plano para os seguintes objetivos:")

    for i, plan_name in enumerate(available_plans, 1):
        # Transforma 'aprender_python' em 'Aprender Python' para exibição
        display_name = plan_name.replace('_', ' ').capitalize()
        print(f"  {i}. {display_name}")

    print("\nQual tipo de plano você gostaria de gerar?")

    try:
        choice_num = int(input("> "))
        if 1 <= choice_num <= len(available_plans):
            chosen_plan_type = available_plans[choice_num - 1]
        else:
            print("Opção inválida. Por favor, escolha um número da lista.")
            return
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")
        return

    print(f"\nExcelente escolha! Vamos criar um plano para '{chosen_plan_type.replace('_', ' ').capitalize()}'.")

    # Coletar dados adicionais do usuário
    deadline = input("Qual é o seu prazo para este objetivo? (ex: 3 meses, 6 semanas)\n> ")

    user_data = {
        "deadline": deadline
    }

    # Gerar e exibir o plano
    print("\nGerando seu plano personalizado...")
    print("-----------------------------------------")

    plan = generator.generate_plan(chosen_plan_type, user_data)

    print(plan)
    print("\nSeu plano está pronto! Deseja fazer algum ajuste? (Funcionalidade de ajuste a ser implementada)")


if __name__ == "__main__":
    main()
