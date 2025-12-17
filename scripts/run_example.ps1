# Example PowerShell script to run the app (edit DB settings in .env first)

python -m app.cli `
  --rooms data/rooms.json `
  --students data/students.json `
  --format json `
  --output output.json
