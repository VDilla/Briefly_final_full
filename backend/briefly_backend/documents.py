import hashlib,zlib
class DocumentService:
    def __init__(self,pool,quota_bytes=50*1024*1024): self.pool,self.quota_bytes=pool,quota_bytes
    def save(self,user_id,assignment_id,filename,content):
        digest=hashlib.sha256(content).hexdigest(); compressed=zlib.compress(content)
        with self.pool.connection() as conn:
            used=conn.execute("SELECT COALESCE(sum(octet_length(content_zlib)),0) FROM documents WHERE user_id=%s",(user_id,)).fetchone()[0]
            if used+len(compressed)>self.quota_bytes: raise ValueError("Your 50 MB storage limit has been reached.")
            return conn.execute("""INSERT INTO documents(id,user_id,assignment_id,filename,content_zlib,content_sha256)
            VALUES(gen_random_uuid(),%s,%s,%s,%s,%s) ON CONFLICT(user_id,assignment_id,content_sha256) DO NOTHING RETURNING id""",(user_id,assignment_id,filename,compressed,digest)).fetchone()
