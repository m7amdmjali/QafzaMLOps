from src.config import RAW_DATA_PATH
import kagglehub
def download_dataset(dataset_name:str):
    path = kagglehub.dataset_download(
        dataset_name,
        output_dir=str(RAW_DATA_PATH)
    )