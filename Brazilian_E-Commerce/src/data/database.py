import sqlite3
from src.config import DATABASE_PATH
from src.config.settings import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME
from sqlalchemy import create_engine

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

class PostgreSQLDatabase:
    def __init__(self):
        self.engine = create_engine(
            f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )

    def create_database_from_tables(self, tables: dict):
        for table_name, df in tables.items():
            df.to_sql(
                name=table_name,
                con=self.engine,
                if_exists="replace",
                index=False
            )

        return self.engine