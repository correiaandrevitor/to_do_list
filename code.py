import json
import os
import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox

# Configurações globais do CustomTkinter
ctk.set_appearance_mode("System")  # Modos: "System" (padrão), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Temas: "blue" (padrão), "green", "dark-blue"

ARQUIVO_TAREFAS = "tarefas.json"
PRIORIDADES = {"alta": "Alta", "média": "Média", "baixa": "Baixa"}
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

    def _carregar(self) -> list[Tarefa]:
        if not os.path.exists(ARQUIVO_TAREFAS):
            return []
        try:
            with open(ARQUIVO_TAREFAS, "r", encoding="utf-8") as f:
                return [Tarefa.from_dict(d) for d in json.load(f)]
        except (json.JSONDecodeError, KeyError):
            return []

    def _salvar(self) -> None:
        with open(ARQUIVO_TAREFAS, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in self.tarefas], f,
                      ensure_ascii=False, indent=2)

    def adicionar_tarefa(self, descricao: str, prioridade: str) -> bool:
        if not descricao.strip():
            return False
        self.tarefas.append(Tarefa(descricao, prioridade))
        self._salvar()
        return True

    def remover_tarefa(self, tarefa: Tarefa) -> None:
        if tarefa in self.tarefas:
            self.tarefas.remove(tarefa)
            self._salvar()

    def alternar_conclusao(self, tarefa: Tarefa) -> None:
        tarefa.concluida = not tarefa.concluida
        self._salvar()

    def limpar_concluidas(self) -> int:
        total_antes = len(self.tarefas)
        self.tarefas = [t for t in self.tarefas if not t.concluida]
        self._salvar()
        return total_antes - len(self.tarefas)

# ─────────────────────────────────────────
#  Interface Gráfica (GUI)
# ─────────────────────────────────────────
class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.gm = GerenciadorTarefas()

        # Configuração da Janela
        self.title("To-Do Lista 📝")
        self.geometry("600x700")

        # Configuração de Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- Cabeçalho ---
        self.header_frame = ctk.CTkFrame(self, corner_radius=0)
        self.header_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        self.label_titulo = ctk.CTkLabel(self.header_frame, text="Minhas Tarefas", font=ctk.CTkFont(size=24, weight="bold"))
        self.label_titulo.pack(pady=10)

        # --- Entrada de Nova Tarefa ---
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.input_frame.grid_columnconfigure(0, weight=1)

        self.entry_tarefa = ctk.CTkEntry(self.input_frame, placeholder_text="O que precisa ser feito?")
        self.entry_tarefa.grid(row=0, column=0, padx=(20, 10), pady=20, sticky="ew")
        self.entry_tarefa.bind("<Return>", lambda event: self.add_tarefa_event())

        self.combo_prioridade = ctk.CTkComboBox(self.input_frame, values=["Alta", "Média", "Baixa"], width=100)
        self.combo_prioridade.set("Média")
        self.combo_prioridade.grid(row=0, column=1, padx=(0, 10), pady=20)

        self.btn_add = ctk.CTkButton(self.input_frame, text="Adicionar", command=self.add_tarefa_event, width=100)
        self.btn_add.grid(row=0, column=2, padx=(0, 20), pady=20)

        # --- Lista de Tarefas (Scrollable) ---
        self.scrollable_frame = ctk.CTkScrollableFrame(self, label_text="Lista de Tarefas")
        self.scrollable_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.scrollable_frame.grid_columnconfigure(0, weight=1)
        self.row_configure(2, weight=1)

        # --- Rodapé / Filtros ---
        self.footer_frame = ctk.CTkFrame(self)
        self.footer_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 20))
        
        self.btn_limpar = ctk.CTkButton(self.footer_frame, text="Limpar Concluídas", fg_color="transparent", border_width=1, command=self.limpar_concluidas_event)
        self.btn_limpar.pack(side="right", padx=20, pady=10)

        self.label_stats = ctk.CTkLabel(self.footer_frame, text="Total: 0 | Pendentes: 0")
        self.label_stats.pack(side="left", padx=20, pady=10)

        self.atualizar_lista()

    def add_tarefa_event(self):
        desc = self.entry_tarefa.get()
        prio = self.combo_prioridade.get().lower()
        if self.gm.adicionar_tarefa(desc, prio):
            self.entry_tarefa.delete(0, 'end')
            self.atualizar_lista()
        else:
            messagebox.showwarning("Aviso", "A descrição não pode ser vazia.")

    def atualizar_lista(self):
        # Limpar widgets atuais no frame de scroll
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        for i, tarefa in enumerate(self.gm.tarefas):
            item_frame = ctk.CTkFrame(self.scrollable_frame)
            item_frame.grid(row=i, column=0, padx=10, pady=5, sticky="ew")
            item_frame.grid_columnconfigure(1, weight=1)

            # Checkbox para status
            check_var = ctk.BooleanVar(value=tarefa.concluida)
            cb = ctk.CTkCheckBox(item_frame, text="", variable=check_var, width=20, 
                                command=lambda t=tarefa: self.toggle_tarefa(t))
            cb.grid(row=0, column=0, padx=(10, 5), pady=10)

            # Descrição e Prioridade
            cor_prio = "red" if tarefa.prioridade == "alta" else "orange" if tarefa.prioridade == "média" else "green"
            icone = ICONE_PRIORIDADE.get(tarefa.prioridade, "🟡")
            
            texto_tarefa = f"{tarefa.descricao}"
            label_tarefa = ctk.CTkLabel(item_frame, text=texto_tarefa, anchor="w", 
                                       font=ctk.CTkFont(slant="italic" if tarefa.concluida else "roman",
                                                       overstrike=tarefa.concluida))
            label_tarefa.grid(row=0, column=1, padx=5, pady=10, sticky="ew")

            # Label de Prioridade
            label_prio = ctk.CTkLabel(item_frame, text=f"{icone} {tarefa.prioridade.capitalize()}", 
                                     text_color=cor_prio, font=ctk.CTkFont(size=11))
            label_prio.grid(row=0, column=2, padx=10, pady=10)

            # Botão Remover
            btn_del = ctk.CTkButton(item_frame, text="🗑️", width=30, fg_color="transparent", 
                                   hover_color="#FF4444", text_color="gray",
                                   command=lambda t=tarefa: self.remover_tarefa_event(t))
            btn_del.grid(row=0, column=3, padx=(5, 10), pady=10)

        # Atualizar estatísticas
        total = len(self.gm.tarefas)
        pendentes = sum(1 for t in self.gm.tarefas if not t.concluida)
        self.label_stats.configure(text=f"Total: {total} | Pendentes: {pendentes}")

    def toggle_tarefa(self, tarefa):
        self.gm.alternar_conclusao(tarefa)
        self.atualizar_lista()

    def remover_tarefa_event(self, tarefa):
        if messagebox.askyesno("Confirmar", f"Deseja remover a tarefa: '{tarefa.descricao}'?"):
            self.gm.remover_tarefa(tarefa)
            self.atualizar_lista()

    def limpar_concluidas_event(self):
        removidas = self.gm.limpar_concluidas()
        if removidas > 0:
            self.atualizar_lista()
            messagebox.showinfo("Sucesso", f"{removidas} tarefa(s) removida(s).")
        else:
            messagebox.showinfo("Informação", "Nenhuma tarefa concluída para remover.")

if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()
