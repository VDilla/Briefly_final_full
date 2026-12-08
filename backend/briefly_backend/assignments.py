class AssignmentService:
    def __init__(self,pool): self.pool=pool
    def list_for_user(self,user_id):
        with self.pool.connection() as conn:
            return conn.execute("SELECT id,title,created_at,updated_at FROM assignments WHERE user_id=%s ORDER BY updated_at DESC",(user_id,)).fetchall()
    def create(self,user_id,title):
        with self.pool.connection() as conn:
            return conn.execute("INSERT INTO assignments(id,user_id,title) VALUES(gen_random_uuid(),%s,%s) RETURNING id,title",(user_id,title)).fetchone()
