import sqlite3
from src.config.paths import DATABASE_PATH
class SQLiteDatabase:
    def __init__(self):
        self.conn = None
        
    def create_database_from_tables(self, db_name:str, tables:dict):
        self.conn = sqlite3.connect(DATABASE_PATH/ db_name)
        for table_name, df in tables.items():
            df.to_sql(
                name=table_name,
                con=self.conn,
                if_exists="replace",
                index=False
            )
        self.conn.commit()
        return self.conn