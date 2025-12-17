# Understanding of the task

Goal: implement a small CLI application that:

1. Creates a relational schema for `rooms` and `students` (many students -> one room).
2. Loads two JSON files into the DB:
   - `rooms.json` contains rooms (`id`, `name`)
   - `students.json` contains students (`id`, `name`, `birthday`, `sex`, `room`)
3. Executes the required aggregate queries **in SQL** (all math on DB side).
4. Outputs the query results in **JSON or XML**.
5. Proposes indexes to optimize those queries and provides SQL statements for them.

Constraints:
- No ORM (only SQL via DB driver).
- Use OOP + SOLID.
- DB can be MySQL or another RDBMS (this project supports PostgreSQL and MySQL).
