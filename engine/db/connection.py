import os
from dotenv import load_dotenv
import psycopg

load_dotenv()


def get_connection() -> psycopg.Connection:
    """Open a PostgreSQL connection using DATABASE_URL from the environment."""
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL is not set. Check your .env file.")
    return psycopg.connect(database_url)


if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database(), current_user, version();")
            db_name, db_user, pg_version = cur.fetchone()
            print("Database connection successful!")
            print(f"Database : {db_name}")
            print(f"User     : {db_user}")
            print(f"Version  : {pg_version.splitlines()[0]}")