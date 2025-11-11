import allure
from playwright.sync_api import Page, expect


class TodoPage:
    """Playwright Page Object for the TodoMVC application"""

    def __init__(self, page: Page):
        self.page = page
        self.new_todo_input = self.page.locator(".new-todo")
        self.todo_items = self.page.locator(".todo-list li")
        self.clear_completed_btn = self.page.locator(".clear-completed")

    @allure.step("Load TodoMVC page: {url}")
    def load(self, url: str):
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")

    @allure.step("Add task: {task_text}")
    def add_task(self, task_text: str, allow_duplicates=False):
        if not task_text:
            allure.attach(
                "Attempted to add empty task, skipping",
                name="Empty task",
                attachment_type=allure.attachment_type.TEXT
            )
            return

        # Retrieve existing tasks
        existing_tasks = [
            t.strip() for t in self.todo_items.all_inner_texts()
        ]

        if not allow_duplicates and task_text.strip() in existing_tasks:
            allure.attach(
                f"Task '{task_text}' already exists, skipping duplicate",
                name="Duplicate task",
                attachment_type=allure.attachment_type.TEXT
            )
            return

        self.new_todo_input.fill(task_text)
        self.new_todo_input.press("Enter")

    @allure.step("Get all tasks")
    def get_tasks(self):
        return self.todo_items.all_inner_texts()

    @allure.step("Complete task at index {index}")
    def complete_task(self, index: int):
        task = self.todo_items.nth(index)
        toggle = task.locator("input.toggle")
        toggle.check()

    @allure.step("Clear completed tasks")
    def clear_completed(self):
        if self.clear_completed_btn.count() > 0:
            self.clear_completed_btn.first.click()

    @allure.step("Delete task by name: {task_name}")
    def delete_task_by_name(self, task_name: str):
        count = self.todo_items.count()

        for i in range(count):
            task = self.todo_items.nth(i)
            text = task.inner_text().strip()

            if text == task_name:
                destroy_btn = task.locator("button.destroy")
                # hover is needed because the delete button appears only on hover in TodoMVC
                task.hover()
                destroy_btn.click()
                break
