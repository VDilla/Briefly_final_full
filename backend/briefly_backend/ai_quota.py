class AIQuotaService:
    DAILY_LIMIT=60
    def __init__(self,pool): self.pool=pool
    def record(self,user_id,event_name,input_tokens=0,output_tokens=0,latency_ms=0):
        with self.pool.connection() as conn:
            conn.execute("INSERT INTO ai_events(user_id,event_name,input_tokens,output_tokens,latency_ms) VALUES(%s,%s,%s,%s,%s)",(user_id,event_name,input_tokens,output_tokens,latency_ms))
    def count_today(self,user_id):
        with self.pool.connection() as conn:
            return conn.execute("SELECT count(*) FROM ai_events WHERE user_id=%s AND created_at >= current_date",(user_id,)).fetchone()[0]
