import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import os


def load_data():
    df = pd.read_csv('data/online_shoppers.csv')
    return df


def handle_missing_values(df):
    missing = df.isnull().sum()
    total_missing = missing.sum()
    if total_missing > 0:
        print(f"  Found {total_missing} missing values across columns")
        cols_with_missing = missing[missing > 0]
        for col in cols_with_missing.index:
            count = cols_with_missing[col]
            if df[col].dtype in ['float64', 'int64', 'int32']:
                df[col] = df[col].fillna(df[col].median())
                print(f"    {col}: filled {count} values with median")
            else:
                mode_val = df[col].mode()[0]
                df[col] = df[col].fillna(mode_val)
                print(f"    {col}: filled {count} values with mode ({mode_val})")
    else:
        print("  No missing values detected in the dataset")
    return df


def encode_categoricals(df):
    encoders = {}

    le_month = LabelEncoder()
    df['Month_encoded'] = le_month.fit_transform(df['Month'].astype(str))
    encoders['Month'] = le_month

    le_visitor = LabelEncoder()
    df['VisitorType_encoded'] = le_visitor.fit_transform(df['VisitorType'].astype(str))
    encoders['VisitorType'] = le_visitor

    df['Weekend'] = df['Weekend'].astype(int)
    df['Revenue'] = df['Revenue'].astype(int)

    return df, encoders


def run_preprocessing():
    df = load_data()
    print(f"  Raw dataset: {df.shape[0]} records, {df.shape[1]} columns")

    print("  Handling missing values...")
    df = handle_missing_values(df)

    print("  Encoding categorical variables...")
    df, encoders = encode_categoricals(df)

    os.makedirs('data', exist_ok=True)
    df.to_csv('data/processed_data.csv', index=False)
    print(f"  Saved processed data: {df.shape[0]} records, {df.shape[1]} features")

    return df, encoders


if __name__ == '__main__':
    run_preprocessing()
