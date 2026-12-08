class NotificationService:
    def __init__(self,pool): self.pool=pool
    def create_once(self,user_id,dedupe_key,message):
        with self.pool.connection() as conn:
            return conn.execute("INSERT INTO notifications(id,user_id,dedupe_key,message) VALUES(gen_random_uuid(),%s,%s,%s) ON CONFLICT(user_id,dedupe_key) DO NOTHING RETURNING id",(user_id,dedupe_key,message)).fetchone()
