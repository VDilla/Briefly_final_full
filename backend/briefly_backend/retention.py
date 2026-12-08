class RetentionService:
    def __init__(self,pool): self.pool=pool
    def purge(self):
        with self.pool.connection() as conn:
            conn.execute("DELETE FROM chat_messages WHERE created_at < now() - interval '90 days'")
            conn.execute("DELETE FROM notifications WHERE read_at IS NOT NULL AND read_at < now() - interval '30 days'")
