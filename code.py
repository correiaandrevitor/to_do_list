def mostrar_menu():
    print("\nTo-Do Lista Menu:")
    print("1. Mostrar Tarefa(s)")
    print("2. Adicionar Tarefa(s)")
    print("3. Remover Tarefa(s)")
    print("4. Sair")

def mostrar_tarefa(tarefa):
    if not tarefa:
        print("\nSem tarefas na lista.")
    else:
        print("\nSua(s) Tarefas")
        for i, t in enumerate(tarefa, start=1):
            print(f"{i}. {t}")

def adicionar_tarefa(tarefa):
    nova_tarefa = input("Insira sua tarefa: ")
    tarefa.append(nova_tarefa)
    print("Tarefa Adicionada.")

def remover_tarefa(tarefa):
    mostrar_tarefa(tarefa)
    try:
        tarefa_num = int(input("Insira um número para remover: "))
        if 1 <= tarefa_num <= len(tarefa):
            remover = tarefa.pop(tarefa_num - 1)
            print(f"Tarefa '{remover}' removida.")
        else:
            print("Número inválido")
    except ValueError:
        print("Por favor, insira um número válido!")

def main():
    tarefa = []
    while True:
        mostrar_menu()
        escolher = input("Escolha uma opção (1-4): ")
        if escolher == '1':
            mostrar_tarefa(tarefa)
        elif escolher == '2':
            adicionar_tarefa(tarefa)
        elif escolher == '3':
            remover_tarefa(tarefa)
        elif escolher == '4':
            print("Adeus!!")
            break
        else:
            print("Escolha inválida. Por favor, escolha um número de 1 a 4.")

if __name__ == "__main__":
    main()
