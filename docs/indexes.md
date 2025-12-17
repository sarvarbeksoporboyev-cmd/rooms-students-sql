# Index optimization notes

The required queries mostly do:

- JOIN students -> rooms on `students.room_id = rooms.id`
- GROUP BY `room_id`
- Conditional aggregation by `sex`
- Aggregations that need scanning birthdays per room (MIN/MAX/AVG of age)

Recommended indexes on `students`:

1. `students(room_id)`
   - speeds up JOIN and grouping by room

2. `students(room_id, sex)`
   - helps the mixed-sex query to group and evaluate the HAVING clause

3. `students(room_id, birthday)`
   - helps age-related aggregates (MIN/MAX of birthday/age per room)

Index SQL is provided in:
- `migrations/002_indexes_postgres.sql`
- `migrations/002_indexes_mysql.sql`
