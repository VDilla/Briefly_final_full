class StorageService:
    def __init__(self,pool): self.pool=pool
    def usage(self,user_id):
        with self.pool.connection() as conn:
            return int(conn.execute("SELECT COALESCE(sum(octet_length(content_zlib)),0) FROM documents WHERE user_id=%s",(user_id,)).fetchone()[0])
