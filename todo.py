from fastapi import APIRouter, Path, HTTPException, status
from typing import List
from model import Todo, TodoItem, TodoItems

# Студент: Юдин Владислав Александрович
# Группа: ИВТ-432Б
STUDENT = {
    "name": "Юдин Владислав Александрович",
    "group": "ИВТ-432Б"
}

todo_router = APIRouter()
todo_list: List[Todo] = []


@todo_router.post("/todo", status_code=201)
async def add_todo(todo: Todo) -> dict:
    """Добавить новую задачу.
    """
    todo_list.append(todo)
    return {
        "message": f"Задача добавлена успешно (id={todo.id}). Работу выполнил: {STUDENT['name']} ({STUDENT['group']})."
    }


@todo_router.get("/todo", response_model=TodoItems)
async def retrieve_todo() -> dict:
    """Получить список задач. Возвращаем только поле item в каждом элементе."""
    items = [TodoItem(item=t.item) for t in todo_list]
    return {"todos": items}


@todo_router.get("/todo/{todo_id}")
async def get_single_todo(todo_id: int = Path(..., title="ID задачи для получения")) -> dict:
    """Получить одну задачу по id, если не найдено — выбрасываем HTTPException 404."""
    for todo in todo_list:
        if todo.id == todo_id:
            return {"todo": todo}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={
            "message": f"Задача с ID {todo_id} не найдена.",
            "student": STUDENT
        },
    )


@todo_router.put("/todo/{todo_id}")
async def update_todo(todo_data: TodoItem, todo_id: int = Path(..., title="ID задачи для обновления")) -> dict:
    """Обновить задачу по id."""
    for todo in todo_list:
        if todo.id == todo_id:
            todo.item = todo_data.item
            return {
                "message": f"Задача (id={todo_id}) успешно обновлена. Автор решения: {STUDENT['name']}"
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"message": f"Задача с ID {todo_id} не найдена (обновление).", "student": STUDENT},
    )


@todo_router.delete("/todo/{todo_id}")
async def delete_single_todo(todo_id: int) -> dict:
    """Удалить задачу по id."""
    for index in range(len(todo_list)):
        todo = todo_list[index]
        if todo.id == todo_id:
            todo_list.pop(index)
            return {
                "message": f"Задача (id={todo_id}) удалена. Выполнил: {STUDENT['name']} ({STUDENT['group']})."
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"message": f"Задача с ID {todo_id} не найдена (удаление).", "student": STUDENT},
    )


@todo_router.delete("/todo")
async def delete_all_todo() -> dict:
    """Удалить все задачи (операция очистки)."""
    todo_list.clear()
    return {"message": f"Все задачи удалены. Автор: {STUDENT['name']}"}
