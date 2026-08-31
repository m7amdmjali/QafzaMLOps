from src.data import DataLoader, SQLiteDatabase, PostgreSQLDatabase
from src.data.download_data import download_dataset
from src.config import RAW_DATA_PATH
def main_SQLite():
    print("Starting data pipeline...")
    # 1. Download dataset from Kaggle
    print("Downloading dataset...")
    download_dataset(
        "olistbr/brazilian-ecommerce"
    )
    # 2. Load CSV files into DataFrames
    print("Loading raw data...")
    loader = DataLoader(
        RAW_DATA_PATH
    )
    tables = loader.load_dataframes(
        prefix="olist_",
        suffix="_dataset"
    )
    print(f"Loaded tables: {list(tables.keys())}")
    # 3. Create SQLite database
    print("Creating database...")
    database = SQLiteDatabase()
    conn = database.create_database_from_tables(
        db_name="olist.db",
        tables=tables
    )
    conn.close()
    print("Database created successfully!")

def main_PostgreSQL():
    print("Starting data pipeline...")

    # 1. Download dataset from Kaggle
    print("Downloading dataset...")
    download_dataset(
        "olistbr/brazilian-ecommerce"
    )

    # 2. Load CSV files into DataFrames
    print("Loading raw data...")
    loader = DataLoader(
        RAW_DATA_PATH
    )

    tables = loader.load_dataframes(
        prefix="olist_",
        suffix="_dataset"
    )

    print(f"Loaded tables: {list(tables.keys())}")

    # 3. Create PostgreSQL tables
    print("Creating PostgreSQL database tables...")
    database = PostgreSQLDatabase()

    database.create_database_from_tables(
        tables=tables
    )

    print("Database tables created successfully!")

if __name__ == "__main__":
    main_PostgreSQL()
