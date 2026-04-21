from typing import Literal
from mcp.server import FastMCP
from pydantic import BaseModel

from src.todo.todo import to_do_list


class Status(BaseModel):
    status: Literal['created', 'failed']
    message: str


mcp = FastMCP("My Server")


@mcp.tool()
def init_to_do_list(name_list: str) -> Status:
    """
    Создаёт новый список дел с указанным именем.
    """
    to_do_list.init_list(name_list)
    return Status(status="created", message=f"Список дел '{name_list}' создан")


@mcp.tool()
def add_task_to_do_list(task: str, list_name: str) -> str:
    """
    Добавляет задачу в существующий список дел.
    Аргументы:
        task (str): Задача для добавления.
        list_name (str): Имя списка дел, в который будет добавлена задача.
    """
    to_do_list.add_task(list_name, task)
    return f"Задача {task} добавлена."


@mcp.resource("to-do://lists", mime_type="text/plain")
def show_lists() -> str:
    """
    Получает все списки дел.
    Возвращает:
        str: Все списки через точку с запятой.
    """
    tasks = to_do_list.get_lists()
    return "; ".join(tasks)

@mcp.resource("to-do://tasks", mime_type="application/json")
def show_tasks() -> str:
    """
    Получает все задачи из указанного списка дел.
    Аргументы:
        name (str): Имя списка дел для получения задач.
    Возвращает:
        str: Все задачи списка через точку с запятой.
    """
    tasks = to_do_list.get_tasks()
    result = "; ".join(f"{k}: {v}" for k, v in tasks.items())
    return result


@mcp.prompt(title="Список дел")
def prompt_to_do_list(names: str) -> str:
    """
        Возвращает инструкции по работе с конкретными списками дел.
        Аргумент 'names' — это список названий списков, с которыми будет работать агент.
    """
    return f"""
        Ты — помощник, который помогает пользователю управлять следующими списками дел: {names}.
		У тебя есть следующие возможности:
			- Создать новый список (если он ещё не существует) с помощью инструмента `init_to_do_list`.
			- Добавить задачу в существующий список с помощью инструмента `add_task_to_do_list`.
			- Просмотреть все существующие списки через ресурс `to-do://lists`.
			- Просмотреть задачи всех списков через ресурс `to-do://tasks`.
    """


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
