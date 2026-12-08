from briefly_backend.config import get_settings,derive_direct_database_url
from briefly_backend.migrate import run_migrations
def main():
    settings=get_settings()
    if not settings["DATABASE_URL"]: raise RuntimeError("DATABASE_URL is required for nightly maintenance.")
    run_migrations(settings["DATABASE_URL"])
    import psycopg
    with psycopg.connect(derive_direct_database_url(settings["DATABASE_URL"])) as conn:
        conn.execute("DELETE FROM chat_messages WHERE created_at < now() - interval '90 days'")
        conn.execute("DELETE FROM notifications WHERE read_at IS NOT NULL AND read_at < now() - interval '30 days'")
        conn.commit()
if __name__=="__main__": main()
