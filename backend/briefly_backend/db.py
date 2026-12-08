import time
from psycopg_pool import ConnectionPool
def create_pool(database_url,**kwargs):
    def configure(conn): conn.prepare_threshold=None
    return ConnectionPool(conninfo=database_url,kwargs={"autocommit":False},configure=configure,open=True,**kwargs)
class transaction:
    def __init__(self,pool,attempts=3): self.pool,self.attempts=pool,attempts
    def __enter__(self):
        for i in range(self.attempts):
            try:
                self.conn=self.pool.getconn(); self.ctx=self.conn.transaction(); self.ctx.__enter__()
                return self.conn
            except Exception:
                if i+1==self.attempts: raise
                time.sleep(2**i)
    def __exit__(self,typ,value,tb):
        try: return self.ctx.__exit__(typ,value,tb)
        finally: self.pool.putconn(self.conn)
