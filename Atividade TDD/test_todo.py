# test_todo.py
import unittest
from todo import ToDoList

class TestToDoList(unittest.TestCase):
    def setUp(self):
        self.todo = ToDoList()

    # TEST-01: criar tarefa válida
    def test_add_task_valid(self):
        tid = self.todo.add_task("Estudar Python", "Fazer exercícios de TDD")
        task = self.todo.get_task(tid)
        self.assertEqual(task.name, "Estudar Python")
        self.assertEqual(task.description, "Fazer exercícios de TDD")
        self.assertEqual(task.status, "pending")

    # TEST-02: criar tarefa sem nome
    def test_add_task_without_name_raises(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("", "Sem nome")

    # TEST-03: marcar como concluída
    def test_mark_completed(self):
        tid = self.todo.add_task("Comprar pão", "Ir à padaria")
        self.todo.mark_completed(tid)
        self.assertEqual(self.todo.get_task(tid).status, "completed")

    # TEST-04: marcar concluída novamente gera erro
    def test_mark_completed_twice_raises(self):
        tid = self.todo.add_task("Lavar louça", "Cozinha")
        self.todo.mark_completed(tid)
        with self.assertRaises(ValueError):
            self.todo.mark_completed(tid)

    # TEST-05: marcar como em andamento
    def test_mark_in_progress(self):
        tid = self.todo.add_task("Ler livro", "Capítulo 1")
        self.todo.mark_in_progress(tid)
        self.assertEqual(self.todo.get_task(tid).status, "in_progress")

    # TEST-06: não pode marcar 'em andamento' uma concluída
    def test_mark_in_progress_after_completed_raises(self):
        tid = self.todo.add_task("Assistir aula", "Matemática")
        self.todo.mark_completed(tid)
        with self.assertRaises(ValueError):
            self.todo.mark_in_progress(tid)

    # TEST-07: editar nome e descrição
    def test_edit_task(self):
        tid = self.todo.add_task("Antigo nome", "Antiga desc")
        self.todo.edit_task(tid, "Novo nome", "Nova desc")
        task = self.todo.get_task(tid)
        self.assertEqual(task.name, "Novo nome")
        self.assertEqual(task.description, "Nova desc")

    # TEST-08: editar tarefa inexistente
    def test_edit_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.edit_task("id-invalido", "x", "y")

    # TEST-09: excluir tarefa existente
    def test_delete_existing_task(self):
        tid = self.todo.add_task("Excluir", "Tarefa temporária")
        self.todo.delete_task(tid)
        with self.assertRaises(KeyError):
            self.todo.get_task(tid)

    # TEST-10: excluir tarefa inexistente
    def test_delete_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.delete_task("id-inexistente")

if __name__ == "__main__":
    unittest.main(verbosity=2)
