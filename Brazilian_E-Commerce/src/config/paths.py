from pathlib import Path

ROOT_DIR = Path(__file__).parents[2]

# Data Constant Paths
DATA_DIR = ROOT_DIR / "datasets"
RAW_DATA_PATH = DATA_DIR / "raw"
ARTIFACTS_DIR = DATA_DIR / "artifacts"
PROCESSED_DIR = DATA_DIR / "processed"

# DataBase Constant Paths
DATABASE_PATH = ROOT_DIR / "database"