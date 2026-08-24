import sys

# Simulação de banco de dados em memória
agendamentos = []

def exibir_menu():
    print("\n--- SISTEMA DE AGENDAMENTO DE SERVIÇOS ---")
    print("1. Agendar novo horário")
    print("2. Listar agendamentos")
    print("3. Sair")

def criar_agendamento():
    print("\n-- Novo Agendamento --")
    cliente = input("Nome do Cliente: ")
    servico = input("Serviço desejado (ex: Corte de Cabelo, Barba): ")
    horario = input("Horário (ex: 14:00): ")
    
    agendamento = {
        "cliente": cliente,
        "servico": servico,
        "horario": horario
    }
    
    agendamentos.append(agendamento)
    print(f"\n✅ Agendamento de {cliente} realizado com sucesso para às {horario}!")

def listar_agendamentos():
    print("\n-- Lista de Agendamentos --")
    if not agendamentos:
        print("Nenhum agendamento encontrado.")
        return
    
    for i, item in enumerate(agendamentos, 1):
        print(f"{i}. Cliente: {item['cliente']} | Serviço: {item['servico']} | Horário: {item['horario']}")

def main():
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção (1-3): ")
        
        if opcao == "1":
            criar_agendamento()
        elif opcao == "2":
            listar_agendamentos()
        elif opcao == "3":
            print("\nSaindo do sistema... Até logo!")
            sys.exit()
        else:
            print("\nOpção inválida. Tente novamente.")

if __name__ == "__main__":
    main()