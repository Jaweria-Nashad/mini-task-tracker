from contextlib import closing
from fastapi import FastAPI, HTTPException, Query
from database import get_connection, initialize_database
from schemas import TaskCreate, TaskUpdate, TaskResponse

DATABASE_PATH = "data/tasks.db"

def create_app(database_path=DATABASE_PATH):
    app = FastAPI(title="Task Tracker API", version="1.0.0")
    initialize_database(database_path)

    @app.post("/tasks", response_model=TaskResponse, status_code=201)
    def create_task(task: TaskCreate):
        with closing(get_connection(database_path)) as connection:
            cursor = connection.execute(
                "INSERT INTO tasks (title, description, priority) VALUES (?, ?, ?)",
                (task.title.strip(), task.description.strip(), task.priority)
            )
            connection.commit()
            row = connection.execute(
                "SELECT * FROM tasks WHERE id = ?", (cursor.lastrowid,)
            ).fetchone()
            return dict(row)

    @app.get("/tasks", response_model=list[TaskResponse])
    def list_tasks(
        status: str | None = Query(default=None, pattern="^(open|in_progress|done)$"),
        priority: str | None = Query(default=None, pattern="^(low|medium|high)$")
    ):
        sql = "SELECT * FROM tasks"
        conditions, values = [], []
        if status:
            conditions.append("status = ?")
            values.append(status)
        if priority:
            conditions.append("priority = ?")
            values.append(priority)
        if conditions:
            sql += " WHERE " + " AND ".join(conditions)
        sql += " ORDER BY id DESC"
        with closing(get_connection(database_path)) as connection:
            return [dict(row) for row in connection.execute(sql, values).fetchall()]

    @app.patch("/tasks/{task_id}", response_model=TaskResponse)
    def update_task(task_id: int, changes: TaskUpdate):
        updates = changes.model_dump(exclude_unset=True)
        if not updates:
            raise HTTPException(status_code=400, detail="Provide at least one field to update.")
        if updates.get("title") is not None:
            updates["title"] = updates["title"].strip()
            if len(updates["title"]) < 3:
                raise HTTPException(status_code=422, detail="Title must contain at least 3 characters.")
        if updates.get("description") is not None:
            updates["description"] = updates["description"].strip()

        columns = [key for key, value in updates.items() if value is not None]
        if not columns:
            raise HTTPException(status_code=400, detail="No valid values were provided.")
        assignments = ", ".join(f"{column} = ?" for column in columns)
        values = [updates[column] for column in columns] + [task_id]

        with closing(get_connection(database_path)) as connection:
            exists = connection.execute("SELECT id FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if exists is None:
                raise HTTPException(status_code=404, detail="Task not found.")
            connection.execute(
                f"UPDATE tasks SET {assignments}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                values
            )
            connection.commit()
            return dict(connection.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone())

    return app

app = create_app()
