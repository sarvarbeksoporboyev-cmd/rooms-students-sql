# Jira ticket decomposition (suggested)

## EPIC: Rooms/Students DB loader + analytics

### TASK-1: Project bootstrap
- Init git repo
- Add `.gitignore`
- Add `requirements.txt`
- Add basic CLI skeleton + README

### TASK-2: Database schema
- Design tables: `rooms`, `students`
- Add migrations: `001_schema_*.sql`
- Validate many-to-one relationship (FK students.room_id -> rooms.id)

### TASK-3: Data loading
- Implement JSON reader
- Implement loader service
- Implement batch insert + upsert

### TASK-4: Analytical queries
- Rooms + student count
- 5 rooms smallest average age
- 5 rooms largest age difference
- Rooms with mixed sexes
- Ensure math is done in SQL (AVG/MIN/MAX, age calc in DB)

### TASK-5: Output formatters
- JSON exporter
- XML exporter

### TASK-6: Index optimization
- Identify columns used in JOIN/GROUP BY/HAVING
- Add `002_indexes_*.sql` migrations
- Document reasoning

### TASK-7: Docs + polishing
- Architecture doc
- Usage examples
- Final check against requirements
