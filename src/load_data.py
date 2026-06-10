from pathlib import Path
import pandas as pd

def import_dataset(*path_part: str):
    data_path = Path(__file__).resolve().parent.parent.joinpath(*path_part)

    return pd.read_csv(data_path)
