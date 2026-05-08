# 📝 To-Do Lista

Aplicação de lista de tarefas simples executada no terminal, desenvolvida em Python. Permite adicionar, visualizar e remover tarefas de forma interativa.

---

## 🚀 Como executar

Certifique-se de ter o **Python 3** instalado. Em seguida, execute:

```bash
python todo.py
```

---

## 📋 Funcionalidades

| Opção | Descrição |
|-------|-----------|
| 1 | Exibe todas as tarefas cadastradas |
| 2 | Adiciona uma nova tarefa |
| 3 | Remove uma tarefa pelo número |
| 4 | Encerra o programa |

---

## 🖥️ Exemplo de uso

```
To-Do Lista Menu:
1. Mostrar Tarefa(s)
2. Adicionar Tarefa(s)
3. Remover Tarefa(s)
4. Sair

Escolha uma opção (1-4): 2
Insira sua tarefa: Estudar Python
Tarefa Adicionada.

Escolha uma opção (1-4): 1

Sua(s) Tarefas
1. Estudar Python

Escolha uma opção (1-4): 3

Sua(s) Tarefas
1. Estudar Python
Insira um número para remover: 1
Tarefa 'Estudar Python' removida.
```

---

## 🐛 Bugs corrigidos

| Local | Problema | Correção |
|-------|----------|----------|
| `mostrar_tarefa` | `star=1` (typo) | `start=1` |
| `mostrar_tarefa` | `print(f"{1}, {tarefa}")` imprimia índice fixo e lista inteira | `print(f"{i}. {t}")` |
| `adicionar_tarefa` | Variável `tarefa` sobrescrevia a lista recebida | Renomeada para `nova_tarefa` |
| `adicionar_tarefa` | Chamava `acresentar_tarefa()` (inexistente) | Substituído por `tarefa.append()` |
| `remover_tarefa` | Chamava `ver_tarefa()` (inexistente) | Substituído por `mostrar_tarefa()` |
| `remover_tarefa` | `except: ValueError:` (sintaxe inválida) | `except ValueError:` |
| `main` | Chamava `ver_tarefa()` (inexistente) | Substituído por `mostrar_tarefa()` |
| `__name__` | `"__else__"` impede execução do programa | Corrigido para `"__main__"` |

---

## 🛠️ Requisitos

- Python 3.6 ou superior
- Nenhuma biblioteca externa necessária
