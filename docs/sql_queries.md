# SQL queries (summary)

The application runs 4 queries:

1. **Rooms and student count**
   - LEFT JOIN students
   - GROUP BY room

2. **5 smallest average age**
   - AVG(age) per room (age computed in SQL)
   - ORDER BY avg_age ASC
   - LIMIT 5

3. **5 largest age difference**
   - (MAX(age) - MIN(age)) per room
   - ORDER BY age_diff DESC
   - LIMIT 5

4. **Rooms with mixed sex**
   - COUNT/SUM per sex per room
   - HAVING male_count > 0 AND female_count > 0
