#!/bin/sh
set -e

# Initialize database based on environment
if [ "$FLASK_ENV" = "development" ]; then
    echo "Initializing SQLite database for development..."
    python init_db.py
else
    
    if [ "$FLASK_ENV" = "staging" ] || [ "$FLASK_ENV" = "production" ]; then
        echo "Waiting for PostgreSQL..."
        
        # Use postgres-specific environment variables
        POSTGRES_HOST=${POSTGRES_HOST:-postgres}
        POSTGRES_PORT=${POSTGRES_PORT:-5432}
        
        
        until pg_isready -h $POSTGRES_HOST -p $POSTGRES_PORT -q; do
            echo "Waiting for PostgreSQL at $POSTGRES_HOST:$POSTGRES_PORT..."
            sleep 2
        done
        
        echo "PostgreSQL is ready! Initializing database..."
        
    fi
fi


exec "$@"