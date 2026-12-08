from pathlib import Path
from .config import derive_direct_database_url
MIGRATIONS=Path(__file__).parent/"migrations"
def run_migrations(database_url):
    import psycopg
    with psycopg.connect(derive_direct_database_url(database_url),autocommit=True) as conn:
        conn.execute("SELECT pg_advisory_lock(84729104)")
        try:
            conn.execute("CREATE TABLE IF NOT EXISTS schema_migrations(version TEXT PRIMARY KEY,applied_at TIMESTAMPTZ NOT NULL DEFAULT now())")
            for path in sorted(MIGRATIONS.glob("*.sql")):
                version=path.name
                if conn.execute("SELECT 1 FROM schema_migrations WHERE version=%s",(version,)).fetchone(): continue
                conn.execute(path.read_text(encoding="utf-8"))
                conn.execute("INSERT INTO schema_migrations(version) VALUES(%s)",(version,))
        finally: conn.execute("SELECT pg_advisory_unlock(84729104)")
