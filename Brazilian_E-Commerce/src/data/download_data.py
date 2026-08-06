from src.config import RAW_DATA_PATH
import kagglehub
def download_dataset(dataset_name: str):
    if RAW_DATA_PATH.exists() and any(RAW_DATA_PATH.iterdir()):
        print("Raw data already exists. Skipping download.")
        return RAW_DATA_PATH
    RAW_DATA_PATH.mkdir(
        parents=True,
        exist_ok=True
    )
    path = kagglehub.dataset_download(
        dataset_name,
        output_dir=str(RAW_DATA_PATH)
    )
    return path