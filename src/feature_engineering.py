import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')


def build_features(df):
    """
    Takes the preprocessed dataframe and creates additional
    interaction features on top of the existing columns.
    Returns the feature matrix X, target y, and column names.
    """
    df = df.copy()

    df['product_page_value'] = df['ProductRelated'] * df['PageValues']

    df['total_pages'] = (df['Administrative'] + df['Informational']
                         + df['ProductRelated'])

    df['total_duration'] = (df['Administrative_Duration']
                            + df['Informational_Duration']
                            + df['ProductRelated_Duration'])

    bounce_exit_sum = df['BounceRates'] + df['ExitRates']
    df['bounce_exit_ratio'] = np.where(
        bounce_exit_sum > 0,
        df['BounceRates'] / bounce_exit_sum,
        0
    )

    df['page_value_per_product'] = np.where(
        df['ProductRelated'] > 0,
        df['PageValues'] / df['ProductRelated'],
        0
    )

    df['duration_per_page'] = np.where(
        df['total_pages'] > 0,
        df['total_duration'] / df['total_pages'],
        0
    )

    feature_cols = [
        'Administrative', 'Administrative_Duration',
        'Informational', 'Informational_Duration',
        'ProductRelated', 'ProductRelated_Duration',
        'BounceRates', 'ExitRates', 'PageValues',
        'SpecialDay', 'Month_encoded', 'OperatingSystems',
        'Browser', 'Region', 'TrafficType',
        'VisitorType_encoded', 'Weekend',
        'product_page_value', 'total_pages', 'total_duration',
        'bounce_exit_ratio', 'page_value_per_product', 'duration_per_page'
    ]

    X = df[feature_cols].fillna(0)
    y = df['Revenue'].astype(int)

    df.to_csv('data/features_engineered.csv', index=False)
    print(f"  Feature matrix: {X.shape[0]} samples, {X.shape[1]} features")
    print(f"  Target balance: {y.value_counts().to_dict()}")

    return X, y, feature_cols


if __name__ == '__main__':
    data = pd.read_csv('data/processed_data.csv')
    X, y, cols = build_features(data)
    print(f"Features: {cols}")
