import unittest
from todo_list import TodoList, Task

class TestTodoList(unittest.TestCase):

    def setUp(self):
        self.todo_list = TodoList()

    def test_01_add_task_successfully(self):
        self.todo_list.add_task("Comprar pão", "Ir à padaria da esquina")
        self.assertEqual(len(self.todo_list.tasks), 1)
        self.assertEqual(self.todo_list.tasks[0].name, "Comprar pão")

    def test_02_reject_task_with_empty_name(self):
        with self.assertRaises(ValueError):
            self.todo_list.add_task("", "Descrição")

    def test_03_mark_task_as_completed(self):
        self.todo_list.add_task("Estudar TDD", "Ler docs")
        self.todo_list.mark_as_completed("Estudar TDD")
        task = self.todo_list.find_task("Estudar TDD")
        self.assertEqual(task.status, "concluída")

    def test_04_cannot_re_complete_a_completed_task(self):
        self.todo_list.add_task("Tarefa 1", "...")
        self.todo_list.mark_as_completed("Tarefa 1")
        self.assertFalse(self.todo_list.mark_as_completed("Tarefa 1"))

    def test_05_mark_task_as_in_progress(self):
        self.todo_list.add_task("Tarefa 2", "...")
        self.todo_list.mark_as_completed("Tarefa 2")
        task_initial = self.todo_list.find_task("Tarefa 2")
        task_initial.status = "em espera" 
        self.todo_list.mark_as_in_progress("Tarefa 2")
        task = self.todo_list.find_task("Tarefa 2")
        self.assertEqual(task.status, "em andamento")

    def test_06_cannot_mark_completed_task_as_in_progress(self):
        self.todo_list.add_task("Tarefa Finalizada", "...")
        self.todo_list.mark_as_completed("Tarefa Finalizada")
        with self.assertRaises(ValueError):
            self.todo_list.mark_as_in_progress("Tarefa Finalizada")

    def test_07_edit_existing_task(self):
        self.todo_list.add_task("Nome Antigo", "Desc Antiga")
        self.todo_list.edit_task("Nome Antigo", "Nome Novo", "Desc Nova")
        task = self.todo_list.find_task("Nome Novo")
        self.assertIsNotNone(task)
        self.assertEqual(task.description, "Desc Nova")
        self.assertIsNone(self.todo_list.find_task("Nome Antigo"))

    def test_08_edit_non_existing_task(self):
        with self.assertRaises(ValueError):
            self.todo_list.edit_task("Inexistente", "Novo Nome", "...")

    def test_09_delete_existing_task(self):
        self.todo_list.add_task("Para deletar", "...")
        self.assertEqual(len(self.todo_list.tasks), 1)
        self.todo_list.delete_task("Para deletar")
        self.assertEqual(len(self.todo_list.tasks), 0)

    def test_10_delete_non_existing_task(self):
        with self.assertRaises(ValueError):
            self.todo_list.delete_task("Inexistente")

if __name__ == '__main__':
    unittest.main(verbosity=2)