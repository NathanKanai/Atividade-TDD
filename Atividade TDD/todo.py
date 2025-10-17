# todo.py
from dataclasses import dataclass, field
from typing import Dict, Optional
import uuid

@dataclass
class Task:
    """
    Representa uma tarefa da lista de afazeres.
    """
    id: str
    name: str
    description: str
    status: str = field(default="pending")  # valores possíveis: pending, in_progress, completed


class ToDoList:
    """
    Sistema simples de lista de tarefas (To-Do List System)
    com funcionalidades CRUD e mudança de status.
    """
    TASK_NOT_FOUND = "Task does not exist."

    def __init__(self):
        # Dicionário de tarefas: {id: Task}
        self.tasks: Dict[str, Task] = {}

    # ---------------------------
    # Requisito Funcional 1: Adicionar Tarefas
    # ---------------------------
    def add_task(self, name: str, description: str) -> str:
        """
        Adiciona uma nova tarefa à lista.
        Lança ValueError se o nome estiver vazio.
        """
        if not name or not name.strip():
            raise ValueError("Task name cannot be empty.")
        task_id = str(uuid.uuid4())
        self.tasks[task_id] = Task(id=task_id, name=name.strip(), description=(description or "").strip())
        return task_id

    # ---------------------------
    # Recuperar uma tarefa (uso interno dos testes)
    # ---------------------------
    def get_task(self, task_id: str) -> Task:
        """
        Retorna uma tarefa pelo ID.
        Lança KeyError se não existir.
        """
        if task_id not in self.tasks:
            raise KeyError(self.TASK_NOT_FOUND)
        return self.tasks[task_id]

    # ---------------------------
    # Requisito Funcional 2: Marcar tarefa como concluída
    # ---------------------------
    def mark_completed(self, task_id: str) -> None:
        """
        Marca uma tarefa como concluída.
        Lança erro se ela já estiver concluída.
        """
        task = self.get_task(task_id)
        if task.status == "completed":
            raise ValueError("Task is already completed.")
        task.status = "completed"

    # ---------------------------
    # Requisito Funcional 3: Marcar tarefa como em andamento
    # ---------------------------
    def mark_in_progress(self, task_id: str) -> None:
        """
        Marca uma tarefa como 'em andamento'.
        Não permite alterar tarefas já concluídas.
        """
        task = self.get_task(task_id)
        if task.status == "completed":
            raise ValueError("Cannot mark a completed task as in progress.")
        task.status = "in_progress"

    # ---------------------------
    # Requisito Funcional 4: Editar tarefa
    # ---------------------------
    def edit_task(self, task_id: str, name: Optional[str], description: Optional[str]) -> None:
        """
        Atualiza nome e/ou descrição de uma tarefa existente.
        Lança erro se tarefa não existir ou nome for vazio.
        """
        task = self.get_task(task_id)
        if name is not None and not name.strip():
            raise ValueError("Task name cannot be empty.")
        if name is not None:
            task.name = name.strip()
        if description is not None:
            task.description = description.strip()

    # ---------------------------
    # Requisito Funcional 5: Excluir tarefa
    # ---------------------------
    def delete_task(self, task_id: str) -> None:
        """
        Remove uma tarefa do sistema.
        Lança KeyError se a tarefa não existir.
        """
        if task_id not in self.tasks:
            raise KeyError(self.TASK_NOT_FOUND)
        del self.tasks[task_id]
