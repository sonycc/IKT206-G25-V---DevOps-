# Setup the environment for SQLite development mode
$env:FLASK_ENV = "development"

python init_db.py

python app.py
