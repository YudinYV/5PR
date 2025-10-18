from fastapi import FastAPI
from todo import todo_router, STUDENT

app = FastAPI(title="Практическая работа №5 — Todo API (ИВТ-432Б)")

app.include_router(todo_router)


@app.get("/info")
async def project_info():
    """Информационная точка — показывает автора работы (студента) и цель проекта."""
    return {
        "student": STUDENT,
        "task": "CRUD-приложение на FastAPI с моделями ответов и обработкой ошибок",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)
