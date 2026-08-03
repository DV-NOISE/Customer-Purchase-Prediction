import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
import xgboost as xgb
import joblib
import os
import warnings
warnings.filterwarnings('ignore')


def train_models(X, y):
    os.makedirs('models', exist_ok=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    joblib.dump(scaler, 'models/scaler.pkl')

    neg_count = int((y_train == 0).sum())
    pos_count = int((y_train == 1).sum())
    xgb_scale_weight = neg_count / pos_count if pos_count > 0 else 1.0
    print(f"  Class distribution in training set: 0={neg_count}, 1={pos_count}")

    models = {}

    print("  Training Logistic Regression...")
    lr = LogisticRegression(max_iter=1000, random_state=42, C=1.0,
                            class_weight='balanced')
    lr.fit(X_train_scaled, y_train)
    models['Logistic Regression'] = lr
    joblib.dump(lr, 'models/logistic_regression.pkl')

    print("  Training Random Forest...")
    rf = RandomForestClassifier(
        n_estimators=200, max_depth=15,
        min_samples_split=5, random_state=42,
        n_jobs=-1, class_weight='balanced'
    )
    rf.fit(X_train, y_train)
    models['Random Forest'] = rf
    joblib.dump(rf, 'models/random_forest.pkl')

    print("  Training XGBoost...")
    xgb_clf = xgb.XGBClassifier(
        n_estimators=200, max_depth=6, learning_rate=0.1,
        subsample=0.8, colsample_bytree=0.8,
        scale_pos_weight=xgb_scale_weight,
        random_state=42, eval_metric='logloss',
        verbosity=0
    )
    xgb_clf.fit(X_train, y_train)
    models['XGBoost'] = xgb_clf
    joblib.dump(xgb_clf, 'models/xgboost.pkl')

    print("  Training SVM...")
    svm_clf = SVC(kernel='rbf', C=1.0, probability=True,
                  random_state=42, class_weight='balanced')
    svm_clf.fit(X_train_scaled, y_train)
    models['SVM'] = svm_clf
    joblib.dump(svm_clf, 'models/svm.pkl')

    print("\n  Running GridSearchCV on Random Forest for hyperparameter tuning...")
    param_grid = {
        'n_estimators': [100, 200, 300],
        'max_depth': [10, 15, 20],
        'min_samples_split': [2, 5, 10]
    }

    grid_search = GridSearchCV(
        RandomForestClassifier(random_state=42, n_jobs=-1, class_weight='balanced'),
        param_grid, cv=3, scoring='f1', n_jobs=-1, verbose=0
    )
    grid_search.fit(X_train, y_train)

    print(f"  Best parameters: {grid_search.best_params_}")
    print(f"  Best cross validated F1: {grid_search.best_score_:.4f}")

    models['Random Forest (Tuned)'] = grid_search.best_estimator_
    joblib.dump(grid_search.best_estimator_, 'models/random_forest_tuned.pkl')

    return models, X_train, X_test, y_train, y_test, X_train_scaled, X_test_scaled, scaler
