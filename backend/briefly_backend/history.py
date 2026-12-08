class HistoryService:
    def __init__(self,pool): self.pool=pool
    def search(self,user_id,assignment_id,query,limit=20):
        sql="SELECT id,role,content,created_at FROM chat_messages WHERE user_id=%s AND assignment_id=%s AND tsv @@ websearch_to_tsquery('english',%s) ORDER BY created_at DESC LIMIT %s"
        with self.pool.connection() as conn: return conn.execute(sql,(user_id,assignment_id,query,limit)).fetchall()
