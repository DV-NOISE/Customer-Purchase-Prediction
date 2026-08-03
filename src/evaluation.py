import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    classification_report, confusion_matrix,
    roc_curve, auc, accuracy_score, f1_score, roc_auc_score
)
import os


def evaluate_models(models, X_train, X_test, y_train, y_test,
                    X_train_scaled, X_test_scaled, feature_names):
    os.makedirs('plots', exist_ok=True)

    results = {}
    scaled_models = {'Logistic Regression', 'SVM'}

    print("\n" + "=" * 60)
    print("MODEL EVALUATION RESULTS")
    print("=" * 60)

    for name, model in models.items():
        if name in scaled_models:
            X_eval = X_test_scaled
        else:
            X_eval = X_test

        y_pred = model.predict(X_eval)
        y_proba = None
        if hasattr(model, 'predict_proba'):
            y_proba = model.predict_proba(X_eval)[:, 1]

        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, zero_division=0)

        if y_proba is not None:
            auc_val = roc_auc_score(y_test, y_proba)
        else:
            auc_val = 0.0

        results[name] = {
            'accuracy': acc,
            'f1_score': f1,
            'auc': auc_val,
            'y_pred': y_pred,
            'y_proba': y_proba
        }

        print(f"\n{name}:")
        print(f"  Accuracy: {acc:.4f}")
        print(f"  F1 Score: {f1:.4f}")
        print(f"  AUC ROC:  {auc_val:.4f}")
        print("\n  Classification Report:")
        report = classification_report(y_test, y_pred, zero_division=0)
        for line in report.split('\n'):
            print(f"    {line}")

    num_models = len(results)
    cols = min(3, num_models)
    rows = (num_models + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(6 * cols, 5 * rows))
    if num_models == 1:
        axes = np.array([axes])
    axes = axes.flatten()

    for idx, (name, res) in enumerate(results.items()):
        cm = confusion_matrix(y_test, res['y_pred'])
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[idx])
        axes[idx].set_title(name, fontsize=11)
        axes[idx].set_xlabel('Predicted')
        axes[idx].set_ylabel('Actual')

    for idx in range(len(results), len(axes)):
        axes[idx].set_visible(False)

    plt.suptitle('Confusion Matrices', fontsize=16, y=1.02)
    plt.tight_layout()
    plt.savefig('plots/confusion_matrices.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("\n  Saved confusion_matrices.png")

    plt.figure(figsize=(10, 8))
    color_list = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
    for idx, (name, res) in enumerate(results.items()):
        if res['y_proba'] is not None:
            fpr, tpr, _ = roc_curve(y_test, res['y_proba'])
            roc_auc = auc(fpr, tpr)
            plt.plot(fpr, tpr, color=color_list[idx % len(color_list)],
                     label=f'{name} (AUC = {roc_auc:.3f})', linewidth=2)

    plt.plot([0, 1], [0, 1], 'k--', alpha=0.5, linewidth=1)
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curves Comparison')
    plt.legend(loc='lower right')
    plt.tight_layout()
    plt.savefig('plots/roc_curves.png', dpi=150)
    plt.close()
    print("  Saved roc_curves.png")

    best_tree = None
    best_tree_name = None
    best_f1 = 0
    for name, model in models.items():
        if hasattr(model, 'feature_importances_'):
            r = results.get(name, {})
            if r.get('f1_score', 0) >= best_f1:
                best_f1 = r['f1_score']
                best_tree = model
                best_tree_name = name

    if best_tree is not None:
        importances = best_tree.feature_importances_
        feat_imp = pd.Series(importances, index=feature_names).sort_values(ascending=True)
        plt.figure(figsize=(10, 8))
        feat_imp.plot(kind='barh', color='#16a085')
        plt.xlabel('Feature Importance')
        plt.title(f'Feature Importance ({best_tree_name})')
        plt.tight_layout()
        plt.savefig('plots/feature_importance.png', dpi=150)
        plt.close()
        print("  Saved feature_importance.png")

    model_names = list(results.keys())
    accuracies = [results[m]['accuracy'] for m in model_names]
    f1_scores = [results[m]['f1_score'] for m in model_names]
    auc_scores = [results[m]['auc'] for m in model_names]

    x = np.arange(len(model_names))
    width = 0.25

    fig, ax = plt.subplots(figsize=(14, 6))
    bar1 = ax.bar(x - width, accuracies, width, label='Accuracy', color='#3498db')
    bar2 = ax.bar(x, f1_scores, width, label='F1 Score', color='#e74c3c')
    bar3 = ax.bar(x + width, auc_scores, width, label='AUC ROC', color='#2ecc71')

    ax.set_xlabel('Model')
    ax.set_ylabel('Score')
    ax.set_title('Model Performance Comparison')
    ax.set_xticks(x)
    ax.set_xticklabels(model_names, rotation=15, ha='right')
    ax.legend()
    ax.set_ylim(0, 1.15)

    for bars in [bar1, bar2, bar3]:
        for bar in bars:
            h = bar.get_height()
            ax.annotate(f'{h:.3f}',
                        xy=(bar.get_x() + bar.get_width() / 2, h),
                        xytext=(0, 3), textcoords='offset points',
                        ha='center', fontsize=8)

    plt.tight_layout()
    plt.savefig('plots/model_comparison.png', dpi=150)
    plt.close()
    print("  Saved model_comparison.png")

    return results
