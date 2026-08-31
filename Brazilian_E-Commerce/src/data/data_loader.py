from pathlib import Path
import pandas as pd

class DataLoader:
    def __init__(self, folder_path: Path):
        self.folder_path = folder_path
    def generate_table_name_mapping(self, prefix:str ="", suffix:str=""):
        name_mapping = dict()
        
        for file in self.folder_path.glob("*.csv"):
            table_name = file.stem.removeprefix(prefix).removesuffix(suffix)
            name_mapping[file.name] = table_name
        return name_mapping

    def load_dataframes(self, prefix:str ="", suffix:str=""):        
        dataframes = dict()
        name_mapping = self.generate_table_name_mapping(prefix=prefix, suffix=suffix)
        for old_name, new_name in name_mapping.items():
            file_path = self.folder_path / old_name
            df = pd.read_csv(file_path)
            dataframes[new_name] = df
        return dataframes
    