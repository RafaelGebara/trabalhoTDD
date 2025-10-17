import unittest
from task import TaskManager, Task

class TestTaskManager(unittest.TestCase):

    # TESTE-01: Criar nova tarefa com nome e descrição válidos
    def test_add_valid_task(self):
        manager = TaskManager()
        task = manager.add_task("Estudar", "Revisar TDD")
        self.assertEqual(task.name, "Estudar")
        self.assertEqual(task.status, "em andamento")

    # TESTE-02: Rejeitar tarefa sem nome
    def test_add_task_without_name(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.add_task("", "Sem nome")

    # TESTE-03: Marcar tarefa como concluída
    def test_mark_task_completed(self):
        manager = TaskManager()
        task = manager.add_task("Estudar", "TDD")
        task.mark_completed()
        self.assertEqual(task.status, "concluída")

    # TESTE-04: Impedir marcar novamente uma tarefa concluída
    def test_mark_completed_twice(self):
        manager = TaskManager()
        task = manager.add_task("Estudar", "TDD")
        task.mark_completed()
        with self.assertRaises(ValueError):
            task.mark_completed()

    # TESTE-05: Marcar tarefa como em andamento
    def test_mark_task_in_progress(self):
        manager = TaskManager()
        task = manager.add_task("Dormir", "Descansar")
        task.mark_in_progress()
        self.assertEqual(task.status, "em andamento")

    # TESTE-06: Impedir marcar como em andamento uma tarefa concluída
    def test_in_progress_after_completed(self):
        manager = TaskManager()
        task = manager.add_task("Treinar", "Academia")
        task.mark_completed()
        with self.assertRaises(ValueError):
            task.mark_in_progress()

    # TESTE-07: Editar tarefa existente
    def test_edit_task(self):
        manager = TaskManager()
        task = manager.add_task("Ler", "Livro de TDD")
        manager.edit_task("Ler", "Ler Python", "Livro de Python")
        edited_task = manager.get_task("Ler Python")
        self.assertEqual(edited_task.name, "Ler Python")
        self.assertEqual(edited_task.description, "Livro de Python")

    # TESTE-08: Impedir edição de tarefa inexistente
    def test_edit_nonexistent_task(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.edit_task("Inexistente", "Novo", "Desc")

    # TESTE-09: Remover tarefa com sucesso
    def test_remove_task(self):
        manager = TaskManager()
        manager.add_task("Limpar", "Casa")
        manager.remove_task("Limpar")
        self.assertIsNone(manager.get_task("Limpar"))

    # TESTE-10: Impedir exclusão de tarefa inexistente
    def test_remove_nonexistent_task(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.remove_task("Fantasma")


if __name__ == "__main__":
    unittest.main()
