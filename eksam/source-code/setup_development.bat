@echo off
REM This script sets up the environment for development with SQLite

REM Set environment variable
SET FLASK_ENV=development

REM Check if database directory exists
if not exist database_file mkdir database_file

REM Initialize databases
python init_db.py

echo.
echo Development environment with SQLite is ready!
echo You can now run the application with: python app.py
echo.
