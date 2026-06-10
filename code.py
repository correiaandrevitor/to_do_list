import json
import os
from datetime import datetime

ARQUIVO_TAREFAS = "tarefas.json"

PRIORIDADES = {"1": "alta", "2": "média", "3": "baixa"}
ICONE_PRIORIDADE = {"alta": "🔴", "média": "🟡", "baixa": "🟢"}


# ─────────────────────────────────────────
#  Modelo
# ─────────────────────────────────────────
class Tarefa:
    def __init__(self, descricao: str, prioridade: str = "média"):
        self.descricao = descricao
        self.prioridade = prioridade
        self.concluida = False
        self.criada_em = datetime.now().strftime("%d/%m/%Y %H:%M")

    def to_dict(self) -> dict:
        return {
            "descricao": self.descricao,
            "prioridade": self.prioridade,
            "concluida": self.concluida,
            "criada_em": self.criada_em,
        }

    @staticmethod
    def from_dict(dados: dict) -> "Tarefa":
        t = Tarefa(dados["descricao"], dados.get("prioridade", "média"))
        t.concluida = dados.get("concluida", False)
        t.criada_em = dados.get("criada_em", "—")
        return t


# ─────────────────────────────────────────
#  Gerenciador
# ─────────────────────────────────────────
class GerenciadorTarefas:
    def __init__(self):
        self.tarefas: list[Tarefa] = self._carregar()

    # ── Persistência ──────────────────────
    def _carregar(self) -> list[Tarefa]:
        if not os.path.exists(ARQUIVO_TAREFAS):
            return []
        try:
            with open(ARQUIVO_TAREFAS, "r", encoding="utf-8") as f:
                return [Tarefa.from_dict(d) for d in json.load(f)]
        except (json.JSONDecodeError, KeyError):
            print("⚠️  Arquivo de tarefas corrompido. Iniciando com lista vazia.")
            return []

    def _salvar(self) -> None:
        with open(ARQUIVO_TAREFAS, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in self.tarefas], f,
                      ensure_ascii=False, indent=2)

    # ── Exibição ──────────────────────────
    def mostrar_tarefas(self, filtro: str | None = None) -> list[Tarefa]:
        """Exibe a lista (opcionalmente filtrada) e retorna as tarefas mostradas."""
        match filtro:
            case "pendentes":
                lista = [t for t in self.tarefas if not t.concluida]
            case "concluidas":
                lista = [t for t in self.tarefas if t.concluida]
            case _:
                lista = list(self.tarefas)

        if not lista:
            print("\n  Nenhuma tarefa encontrada.")
            return lista

        print("\n" + "─" * 60)
        print(f"  {'#':<4} {'TAREFA':<30} {'PRIOR.':<10} STATUS")
        print("─" * 60)

        for i, t in enumerate(lista, start=1):
            status = "✅" if t.concluida else "⬜"
            icone = ICONE_PRIORIDADE.get(t.prioridade, "🟡")
            desc = t.descricao[:28] + ".." if len(t.descricao) > 30 else t.descricao
            print(f"  {i:<4} {desc:<30} {icone} {t.prioridade:<8} {status}")

        print("─" * 60)
        total = len(self.tarefas)
        concluidas = sum(1 for t in self.tarefas if t.concluida)
        print(f"  Total: {total}  ✅ {concluidas} concluída(s)  ⬜ {total - concluidas} pendente(s)")
        print("─" * 60)
        return lista

    # ── Ações ─────────────────────────────
    def adicionar_tarefa(self) -> None:
        print("\n── Adicionar Tarefa ─────────────────────")
        descricao = input("  Descrição: ").strip()
        if not descricao:
            print("  ⚠️  A descrição não pode ser vazia.")
            return

        print("  Prioridade → [1] Alta  [2] Média  [3] Baixa  (Enter = Média)")
        prioridade = PRIORIDADES.get(input("  Escolha: ").strip(), "média")

        self.tarefas.append(Tarefa(descricao, prioridade))
        self._salvar()
        print(f"  ✅ Tarefa adicionada com prioridade '{prioridade}'.")

    def concluir_tarefa(self) -> None:
        pendentes = self.mostrar_tarefas(filtro="pendentes")
        if not pendentes:
            return
        num = _ler_numero("\n  Número para marcar como concluída (0 cancela): ",
                          len(pendentes))
        if num is None:
            return
        pendentes[num - 1].concluida = True
        self._salvar()
        print(f"  ✅ '{pendentes[num - 1].descricao}' marcada como concluída!")

    def editar_tarefa(self) -> None:
        lista = self.mostrar_tarefas()
        if not lista:
            return
        num = _ler_numero("\n  Número para editar (0 cancela): ", len(lista))
        if num is None:
            return

        t = lista[num - 1]
        print(f"\n  Descrição atual : {t.descricao}")
        nova_desc = input("  Nova descrição  (Enter para manter): ").strip()
        if nova_desc:
            t.descricao = nova_desc

        print(f"  Prioridade atual: {t.prioridade}")
        print("  [1] Alta  [2] Média  [3] Baixa  (Enter para manter)")
        escolha = input("  Nova prioridade : ").strip()
        if escolha in PRIORIDADES:
            t.prioridade = PRIORIDADES[escolha]

        self._salvar()
        print("  ✅ Tarefa atualizada.")

    def remover_tarefa(self) -> None:
        lista = self.mostrar_tarefas()
        if not lista:
            return
        num = _ler_numero("\n  Número para remover (0 cancela): ", len(lista))
        if num is None:
            return
        removida = lista[num - 1]
        self.tarefas.remove(removida)
        self._salvar()
        print(f"  🗑️  '{removida.descricao}' removida.")

    def limpar_concluidas(self) -> None:
        concluidas = [t for t in self.tarefas if t.concluida]
        if not concluidas:
            print("\n  Nenhuma tarefa concluída para remover.")
            return
        resp = input(f"\n  Remover {len(concluidas)} tarefa(s) concluída(s)? (s/n): ").strip().lower()
        if resp == "s":
            self.tarefas = [t for t in self.tarefas if not t.concluida]
            self._salvar()
            print(f"  🗑️  {len(concluidas)} tarefa(s) removida(s).")


# ─────────────────────────────────────────
#  Utilitários
# ─────────────────────────────────────────
def _ler_numero(prompt: str, maximo: int) -> int | None:
    """Lê um número entre 1 e máximo; retorna None se o usuário digitar 0 ou inválido."""
    try:
        num = int(input(prompt))
        if num == 0:
            return None
        if 1 <= num <= maximo:
            return num
        print("  ⚠️  Número fora do intervalo.")
    except ValueError:
        print("  ⚠️  Por favor, insira um número válido.")
    return None


def mostrar_menu() -> None:
    print("\n" + "═" * 38)
    print("          📝  TO-DO LISTA")
    print("═" * 38)
    print("  1. 📋  Mostrar todas as tarefas")
    print("  2. ➕  Adicionar tarefa")
    print("  3. ✅  Concluir tarefa")
    print("  4. ✏️   Editar tarefa")
    print("  5. 🗑️   Remover tarefa")
    print("  6. 🧹  Limpar tarefas concluídas")
    print("  7. 🚪  Sair")
    print("═" * 38)


# ─────────────────────────────────────────
#  Ponto de entrada
# ─────────────────────────────────────────
def main() -> None:
    print("\n  Bem-vindo ao To-Do Lista! 📝")
    gm = GerenciadorTarefas()

    acoes = {
        "1": gm.mostrar_tarefas,
        "2": gm.adicionar_tarefa,
        "3": gm.concluir_tarefa,
        "4": gm.editar_tarefa,
        "5": gm.remover_tarefa,
        "6": gm.limpar_concluidas,
    }

    while True:
        mostrar_menu()
        escolha = input("  Escolha uma opção (1-7): ").strip()

        if escolha == "7":
            print("\n  Adeus! Até logo. 👋\n")
            break
        elif escolha in acoes:
            acoes[escolha]()
        else:
            print("  ⚠️  Opção inválida. Escolha um número de 1 a 7.")


if __name__ == "__main__":
    main()
