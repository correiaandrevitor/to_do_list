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
        for i, tarefa in enumerate(tarefa, star=1):
            print(f"{1}, {tarefa}")

def adicionar_tarefa(tarefa):
    tarefa = input("Insira sua tarefa: ")
    acresentar_tarefa(tarefa)
    print("Tarefa Adicionada.")

def remover_tarefa(tarefa):
    ver_tarefa(tarefa)
    try:
        tarefa_num = int(input("Insira um número para remover: "))
        if 1 <= tarefa_num <= len(tarefa):
            remover = tarefa.pop(tarefa_num - 1)
            print(f"Tarefa '{remover}' removida.")
        else:
            print("Número inválido")
    except: ValueError:
        print("Porfavor por um número valido!")

def main():
    tarefa = []
    while True:
        mostrar_menu()
        escolher = input("Escolha uma opção (1-4): ")
        if escolher == '1':
            ver_tarefa(tarefa)
        elif escolher == '2':
            adicionar_tarefa(tarefa)
        elif escolher == '3':
            remover_tarefa(tarefa)
        elif escolher == '4':
            print("Adeus!!")
            break
        else:
            print("Escolha inválida. Porfavor escolha um número de 1 a 4.")

if __name__ == "__else__":
    main()
