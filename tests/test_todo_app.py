import pytest
import allure
from pages.todo_page import TodoPage

@pytest.mark.usefixtures("page")
@allure.feature("Todo App")
class TestTodoApp:

    @allure.story("Add Task")
    @allure.title("Verify a task can be added")
    @allure.description("This test adds a task to the todo list and verifies it appears in the list")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_task(self, page, config):
        todo = TodoPage(page)

        with allure.step("Load the Todo app"):
            todo.load(config['base_url'])

        with allure.step("Add task: 'Buy milk'"):
            todo.add_task("Buy milk")

        with allure.step("Get all tasks"):
            tasks = todo.get_tasks()     # returns list[str]

        with allure.step("Verify 'Buy milk' is in the task list"):
            assert "Buy milk" in tasks

    @allure.story("Complete and Clear Task")
    @allure.title("Verify completing and clearing a task works")
    @allure.description("This test marks a task as completed and then clears it from the list")
    @allure.severity(allure.severity_level.NORMAL)
    def test_complete_and_clear_task(self, page, config):
        todo = TodoPage(page)

        with allure.step("Load the Todo app"):
            todo.load(config['base_url'])

        with allure.step("Add task: 'Go running'"):
            todo.add_task("Go running")

        with allure.step("Complete the first task"):
            todo.complete_task(0)

        with allure.step("Clear completed tasks"):
            todo.clear_completed()

        with allure.step("Get all tasks and verify the list is empty"):
            tasks = todo.get_tasks()
            assert len(tasks) == 0
