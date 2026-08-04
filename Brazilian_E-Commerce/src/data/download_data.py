from src.config.paths import *
import kagglehub

path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce",
    output_dir=str(RAW_DATA_PATH)
)
print(path)