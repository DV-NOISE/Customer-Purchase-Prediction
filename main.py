import os
import sys
import warnings
warnings.filterwarnings('ignore')

from src.data_loader import download_dataset
from src.data_preprocessing import run_preprocessing
from src.eda import run_eda
from src.feature_engineering import build_features
from src.model_training import train_models
from src.evaluation import evaluate_models
from report_generator import generate_report


def main():
    print("=" * 60)
    print("  CUSTOMER PURCHASE PREDICTION SYSTEM")
    print("  Using: Online Shoppers Purchasing Intention Dataset")
    print("=" * 60)

    print("\n[Step 1/7] Downloading dataset from Kaggle...")
    raw_df = download_dataset()

    print("\n[Step 2/7] Preprocessing data...")
    processed_df, encoders = run_preprocessing()

    print("\n[Step 3/7] Running exploratory data analysis...")
    processed_df = run_eda(processed_df)

    print("\n[Step 4/7] Engineering features...")
    X, y, feature_names = build_features(processed_df)

    print("\n[Step 5/7] Training classification models...")
    (models, X_train, X_test, y_train, y_test,
     X_train_scaled, X_test_scaled, scaler) = train_models(X, y)

    print("\n[Step 6/7] Evaluating models...")
    results = evaluate_models(
        models, X_train, X_test, y_train, y_test,
        X_train_scaled, X_test_scaled, feature_names
    )

    print("\n[Step 7/7] Generating project report (DOCX)...")
    generate_report(processed_df, results, feature_names)

    print("\n" + "=" * 60)
    print("  PIPELINE COMPLETE")
    print("=" * 60)
    print("\n  Outputs generated:")
    print("    Dataset         ->  data/online_shoppers.csv")
    print("    Processed data  ->  data/processed_data.csv")
    print("    Visualizations  ->  plots/")
    print("    Trained models  ->  models/")
    print("    Project report  ->  Project_Report.docx")
    print()


if __name__ == '__main__':
    main()
