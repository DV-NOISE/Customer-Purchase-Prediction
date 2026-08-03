import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os


def run_eda(df):
    os.makedirs('plots', exist_ok=True)

    sns.set_style('whitegrid')
    plt.rcParams['figure.figsize'] = (10, 6)
    plt.rcParams['font.size'] = 12

    rev_counts = df['Revenue'].value_counts()
    labels = ['No Purchase', 'Purchase']
    colors = ['#e74c3c', '#2ecc71']
    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, [rev_counts.get(0, 0), rev_counts.get(1, 0)], color=colors,
                   edgecolor='white', width=0.5)
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, h + 100,
                 f'{int(h)} ({h/len(df)*100:.1f}%)', ha='center', fontsize=12)
    plt.ylabel('Number of Sessions')
    plt.title('Purchase vs Non Purchase Sessions')
    plt.tight_layout()
    plt.savefig('plots/revenue_distribution.png', dpi=150)
    plt.close()
    print("  Saved revenue_distribution.png")

    if 'Month' in df.columns:
        month_order = ['Feb', 'Mar', 'May', 'June', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        available_months = [m for m in month_order if m in df['Month'].unique()]
        month_data = df.groupby(['Month', 'Revenue']).size().unstack(fill_value=0)
        month_data = month_data.reindex(available_months)
        plt.figure(figsize=(12, 6))
        month_data.plot(kind='bar', stacked=True, color=['#3498db', '#e74c3c'], ax=plt.gca())
        plt.xlabel('Month')
        plt.ylabel('Number of Sessions')
        plt.title('Monthly Session Volume by Purchase Outcome')
        plt.legend(['No Purchase', 'Purchase'], loc='upper right')
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig('plots/monthly_sessions.png', dpi=150)
        plt.close()
        print("  Saved monthly_sessions.png")

    if 'VisitorType' in df.columns:
        visitor_counts = df['VisitorType'].value_counts()
        plt.figure(figsize=(8, 8))
        pie_colors = ['#3498db', '#2ecc71', '#f39c12']
        plt.pie(visitor_counts.values, labels=visitor_counts.index, autopct='%1.1f%%',
                colors=pie_colors[:len(visitor_counts)], startangle=140,
                textprops={'fontsize': 12})
        plt.title('Visitor Type Distribution')
        plt.tight_layout()
        plt.savefig('plots/visitor_type_distribution.png', dpi=150)
        plt.close()
        print("  Saved visitor_type_distribution.png")

    plt.figure(figsize=(10, 6))
    purchase_data = df[df['Revenue'] == 1]['PageValues']
    no_purchase_data = df[df['Revenue'] == 0]['PageValues']
    bp = plt.boxplot([no_purchase_data, purchase_data],
                     tick_labels=['No Purchase', 'Purchase'],
                     patch_artist=True, showfliers=False)
    bp['boxes'][0].set_facecolor('#3498db')
    bp['boxes'][1].set_facecolor('#e74c3c')
    plt.ylabel('Page Value')
    plt.title('Page Values Distribution by Purchase Outcome')
    plt.tight_layout()
    plt.savefig('plots/pagevalues_by_revenue.png', dpi=150)
    plt.close()
    print("  Saved pagevalues_by_revenue.png")

    plt.figure(figsize=(10, 7))
    sample = df.sample(min(3000, len(df)), random_state=42)
    scatter_colors = sample['Revenue'].map({0: '#3498db', 1: '#e74c3c'})
    plt.scatter(sample['BounceRates'], sample['ExitRates'],
                c=scatter_colors, alpha=0.4, s=15)
    plt.xlabel('Bounce Rate')
    plt.ylabel('Exit Rate')
    plt.title('Bounce Rate vs Exit Rate (colored by Purchase)')
    import matplotlib.patches as mpatches
    legend_elements = [mpatches.Patch(color='#3498db', label='No Purchase'),
                       mpatches.Patch(color='#e74c3c', label='Purchase')]
    plt.legend(handles=legend_elements)
    plt.tight_layout()
    plt.savefig('plots/bounce_vs_exit.png', dpi=150)
    plt.close()
    print("  Saved bounce_vs_exit.png")

    numeric_cols = ['Administrative', 'Administrative_Duration', 'Informational',
                    'Informational_Duration', 'ProductRelated', 'ProductRelated_Duration',
                    'BounceRates', 'ExitRates', 'PageValues', 'SpecialDay']
    available_nums = [c for c in numeric_cols if c in df.columns]
    if len(available_nums) > 2:
        corr = df[available_nums].corr()
        plt.figure(figsize=(12, 9))
        sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0,
                    square=True, linewidths=0.5)
        plt.title('Correlation Heatmap of Numerical Features')
        plt.tight_layout()
        plt.savefig('plots/correlation_heatmap.png', dpi=150)
        plt.close()
        print("  Saved correlation_heatmap.png")

    key_features = ['PageValues', 'ProductRelated_Duration', 'BounceRates', 'ExitRates']
    available_keys = [f for f in key_features if f in df.columns]
    if available_keys:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        axes = axes.flatten()
        for idx, feat in enumerate(available_keys):
            ax = axes[idx]
            df[df['Revenue'] == 0][feat].hist(bins=40, alpha=0.6, color='#3498db',
                                               label='No Purchase', ax=ax, density=True)
            df[df['Revenue'] == 1][feat].hist(bins=40, alpha=0.6, color='#e74c3c',
                                               label='Purchase', ax=ax, density=True)
            ax.set_title(f'{feat} Distribution')
            ax.legend(fontsize=9)
        for idx in range(len(available_keys), len(axes)):
            axes[idx].set_visible(False)
        plt.suptitle('Key Feature Distributions by Purchase Outcome', fontsize=14)
        plt.tight_layout()
        plt.savefig('plots/feature_distributions.png', dpi=150)
        plt.close()
        print("  Saved feature_distributions.png")

    weekend_purchase = df.groupby('Weekend')['Revenue'].mean() * 100
    plt.figure(figsize=(8, 5))
    bar_labels = ['Weekday', 'Weekend']
    bar_vals = [weekend_purchase.get(0, 0), weekend_purchase.get(1, 0)]
    bars = plt.bar(bar_labels, bar_vals, color=['#9b59b6', '#f39c12'],
                   edgecolor='white', width=0.4)
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, h + 0.3,
                 f'{h:.1f}%', ha='center', fontsize=12)
    plt.ylabel('Purchase Rate (%)')
    plt.title('Purchase Rate: Weekday vs Weekend')
    plt.tight_layout()
    plt.savefig('plots/weekend_purchase_rate.png', dpi=150)
    plt.close()
    print("  Saved weekend_purchase_rate.png")

    print("  EDA complete. All plots saved to plots/ directory.")
    return df


if __name__ == '__main__':
    data = pd.read_csv('data/processed_data.csv')
    run_eda(data)
