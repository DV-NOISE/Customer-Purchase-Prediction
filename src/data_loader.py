import kagglehub
import pandas as pd
import os
import shutil
import glob


def download_dataset():
    """
    Downloads the Online Shoppers Purchasing Intention dataset
    from Kaggle using kagglehub and saves it locally.
    """
    os.makedirs('data', exist_ok=True)

    print("  Downloading from Kaggle: Online Shoppers Purchasing Intention Dataset...")
    path = kagglehub.dataset_download(
        "imakash3011/online-shoppers-purchasing-intention-dataset"
    )
    print(f"  Cache location: {path}")

    csv_files = glob.glob(os.path.join(path, '**', '*.csv'), recursive=True)
    if not csv_files:
        raise FileNotFoundError("Could not find any CSV file in the downloaded dataset")

    src_file = csv_files[0]
    dst_file = os.path.join('data', 'online_shoppers.csv')
    shutil.copy2(src_file, dst_file)

    df = pd.read_csv(dst_file)
    print(f"  Loaded dataset: {df.shape[0]} records, {df.shape[1]} columns")
    print(f"  Target distribution (Revenue): {df['Revenue'].value_counts().to_dict()}")

    return df


if __name__ == '__main__':
    download_dataset()
