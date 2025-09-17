#! /usr/bin/sh

# default postgres db port
POSTGRES_SERVER=postgres
POSTGRES_PORT=5432

# Let the DB start
echo "Waiting for database on ${POSTGRES_SERVER}:${POSTGRES_PORT}... "

while ! nc -z "$POSTGRES_SERVER" "$POSTGRES_PORT"; do
  sleep 0.1
done

echo "PostgreSQL is ready to accept connection..."
