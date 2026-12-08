class PgVectorStore:
    """Parameterised pgvector adapter with tenant and assignment scoping."""
    def __init__(self,connection): self.connection=connection
    def search_vector(self,user_id,assignment_id,vector,limit=6):
        sql="""SELECT id,content,source_name,page,1-(embedding <=> %s::vector) AS score
        FROM document_chunks WHERE user_id=%s AND assignment_id=%s
        ORDER BY embedding <=> %s::vector LIMIT %s"""
        with self.connection.cursor() as cur:
            cur.execute(sql,(str(vector),user_id,assignment_id,str(vector),limit))
            return cur.fetchall()
    def search_fts(self,user_id,assignment_id,query,limit=6):
        sql="""SELECT id,content,source_name,page,ts_rank(tsv,websearch_to_tsquery('english',%s)) AS score
        FROM document_chunks WHERE user_id=%s AND assignment_id=%s
        AND tsv @@ websearch_to_tsquery('english',%s) ORDER BY score DESC LIMIT %s"""
        with self.connection.cursor() as cur:
            cur.execute(sql,(query,user_id,assignment_id,query,limit))
            return cur.fetchall()
