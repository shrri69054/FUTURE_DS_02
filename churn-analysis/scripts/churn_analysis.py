"""
Customer Retention & Churn Analysis
Future Interns – Data Science & Analytics Task 2 (2026)
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings('ignore')

# ─── Style Config ──────────────────────────────────────────────────────────────
COLORS = {
    'primary':   '#2C3E50',
    'churn':     '#E74C3C',
    'retain':    '#27AE60',
    'accent1':   '#3498DB',
    'accent2':   '#F39C12',
    'accent3':   '#9B59B6',
    'bg':        '#F8F9FA',
    'grid':      '#DEE2E6',
}
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.facecolor': COLORS['bg'],
    'figure.facecolor': 'white',
    'axes.grid': True,
    'grid.color': COLORS['grid'],
    'grid.linewidth': 0.5,
})

# ─── Load Data ─────────────────────────────────────────────────────────────────
df = pd.read_csv('/home/claude/churn-analysis/data/telco_churn.csv')
df['ChurnBinary'] = (df['Churn'] == 'Yes').astype(int)
total = len(df)
churned = df['ChurnBinary'].sum()
retained = total - churned
churn_rate = churned / total

print(f"Dataset: {total} customers | Churn rate: {churn_rate:.1%}")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 1 – Executive Summary Dashboard
# ═══════════════════════════════════════════════════════════════════════════════
fig = plt.figure(figsize=(20, 12), facecolor='white')
fig.suptitle('Customer Retention & Churn Analysis – Executive Summary',
             fontsize=22, fontweight='bold', color=COLORS['primary'], y=0.98)

gs = GridSpec(3, 4, figure=fig, hspace=0.45, wspace=0.4)

# ── KPI Cards (top row) ───────────────────────────────────────────────────────
kpis = [
    ('Total Customers', f'{total:,}', COLORS['primary']),
    ('Churned', f'{churned:,}', COLORS['churn']),
    ('Retained', f'{retained:,}', COLORS['retain']),
    ('Churn Rate', f'{churn_rate:.1%}', COLORS['accent2']),
]
for i, (label, value, color) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor(color)
    ax.text(0.5, 0.6, value, ha='center', va='center', fontsize=28,
            fontweight='bold', color='white', transform=ax.transAxes)
    ax.text(0.5, 0.2, label, ha='center', va='center', fontsize=12,
            color='white', alpha=0.9, transform=ax.transAxes)
    ax.axis('off')

# ── Churn by Contract ─────────────────────────────────────────────────────────
ax2 = fig.add_subplot(gs[1, :2])
contract_churn = df.groupby('Contract')['ChurnBinary'].mean() * 100
bars = ax2.bar(contract_churn.index, contract_churn.values,
               color=[COLORS['churn'], COLORS['accent2'], COLORS['retain']],
               edgecolor='white', linewidth=1.5)
for bar, val in zip(bars, contract_churn.values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', fontsize=11, fontweight='bold')
ax2.set_title('Churn Rate by Contract Type', fontsize=13, fontweight='bold',
              color=COLORS['primary'])
ax2.set_ylabel('Churn Rate (%)')
ax2.set_ylim(0, contract_churn.max() * 1.2)

# ── Churn by Internet Service ─────────────────────────────────────────────────
ax3 = fig.add_subplot(gs[1, 2:])
inet_churn = df.groupby('InternetService')['ChurnBinary'].mean() * 100
bars3 = ax3.bar(inet_churn.index, inet_churn.values,
                color=[COLORS['accent1'], COLORS['churn'], COLORS['retain']],
                edgecolor='white', linewidth=1.5)
for bar, val in zip(bars3, inet_churn.values):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', fontsize=11, fontweight='bold')
ax3.set_title('Churn Rate by Internet Service', fontsize=13, fontweight='bold',
              color=COLORS['primary'])
ax3.set_ylabel('Churn Rate (%)')

# ── Tenure Distribution ───────────────────────────────────────────────────────
ax4 = fig.add_subplot(gs[2, :2])
ax4.hist(df[df['Churn']=='No']['tenure'], bins=30, alpha=0.7,
         color=COLORS['retain'], label='Retained', density=True)
ax4.hist(df[df['Churn']=='Yes']['tenure'], bins=30, alpha=0.7,
         color=COLORS['churn'], label='Churned', density=True)
ax4.set_title('Tenure Distribution: Churned vs Retained', fontsize=13,
              fontweight='bold', color=COLORS['primary'])
ax4.set_xlabel('Tenure (months)')
ax4.set_ylabel('Density')
ax4.legend()

# ── Monthly Charges Box ───────────────────────────────────────────────────────
ax5 = fig.add_subplot(gs[2, 2:])
churn_groups = [df[df['Churn']=='No']['MonthlyCharges'].values,
                df[df['Churn']=='Yes']['MonthlyCharges'].values]
bp = ax5.boxplot(churn_groups, patch_artist=True,
                 labels=['Retained', 'Churned'],
                 medianprops={'color': 'white', 'linewidth': 2})
bp['boxes'][0].set_facecolor(COLORS['retain'])
bp['boxes'][1].set_facecolor(COLORS['churn'])
ax5.set_title('Monthly Charges: Churned vs Retained', fontsize=13,
              fontweight='bold', color=COLORS['primary'])
ax5.set_ylabel('Monthly Charges ($)')

plt.savefig('/home/claude/churn-analysis/dashboard/01_executive_summary.png',
            dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("✓ Chart 1: Executive Summary")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 2 – Churn Drivers Deep Dive
# ═══════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(2, 3, figsize=(18, 11))
fig.suptitle('Key Churn Drivers – Segment Analysis',
             fontsize=18, fontweight='bold', color=COLORS['primary'])

features = [
    ('PaymentMethod', 'Payment Method'),
    ('OnlineSecurity', 'Online Security'),
    ('TechSupport', 'Tech Support'),
    ('Contract', 'Contract Type'),
    ('SeniorCitizen', 'Senior Citizen'),
    ('Partner', 'Has Partner'),
]

for ax, (col, title) in zip(axes.flatten(), features):
    group = df.groupby(col)['ChurnBinary'].mean() * 100
    group = group.sort_values(ascending=True)
    colors_bar = [COLORS['retain'] if v < churn_rate*100 else COLORS['churn']
                  for v in group.values]
    bars = ax.barh(group.index.astype(str), group.values,
                   color=colors_bar, edgecolor='white', linewidth=1)
    for bar, val in zip(bars, group.values):
        ax.text(val + 0.5, bar.get_y() + bar.get_height()/2,
                f'{val:.1f}%', va='center', fontsize=10, fontweight='bold')
    ax.axvline(churn_rate * 100, color=COLORS['accent2'],
               linestyle='--', linewidth=1.5, alpha=0.8, label=f'Avg {churn_rate:.1%}')
    ax.set_title(title, fontsize=12, fontweight='bold', color=COLORS['primary'])
    ax.set_xlabel('Churn Rate (%)')
    ax.legend(fontsize=9)

plt.tight_layout()
plt.savefig('/home/claude/churn-analysis/dashboard/02_churn_drivers.png',
            dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("✓ Chart 2: Churn Drivers")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 3 – Cohort Retention Analysis
# ═══════════════════════════════════════════════════════════════════════════════
# Build cohort table: retention by tenure bucket
df['TenureBucket'] = pd.cut(df['tenure'],
    bins=[0, 6, 12, 24, 36, 48, 72],
    labels=['0-6m', '7-12m', '13-24m', '25-36m', '37-48m', '49-72m'])

cohort = df.groupby(['TenureBucket', 'Churn']).size().unstack(fill_value=0)
cohort['RetentionRate'] = cohort['No'] / (cohort['No'] + cohort['Yes']) * 100
cohort['ChurnRate'] = cohort['Yes'] / (cohort['No'] + cohort['Yes']) * 100

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Cohort Retention Analysis – Customer Lifecycle',
             fontsize=16, fontweight='bold', color=COLORS['primary'])

# Retention rate by tenure
ax1.plot(cohort.index, cohort['RetentionRate'], 'o-',
         color=COLORS['retain'], linewidth=2.5, markersize=8, label='Retention Rate')
ax1.fill_between(range(len(cohort)), cohort['RetentionRate'],
                 alpha=0.15, color=COLORS['retain'])
ax1.plot(cohort.index, cohort['ChurnRate'], 's--',
         color=COLORS['churn'], linewidth=2, markersize=7, label='Churn Rate')
for i, (ret, churn_r) in enumerate(zip(cohort['RetentionRate'], cohort['ChurnRate'])):
    ax1.annotate(f'{ret:.0f}%', (i, ret), textcoords="offset points",
                 xytext=(0, 8), ha='center', fontsize=9, color=COLORS['retain'])
ax1.set_title('Retention vs Churn Rate by Tenure', fontsize=13, fontweight='bold')
ax1.set_ylabel('Rate (%)')
ax1.set_ylim(0, 105)
ax1.legend()

# Stacked bar by tenure
width = 0.6
retained_vals = cohort['No'].values
churned_vals = cohort['Yes'].values
x = np.arange(len(cohort))
ax2.bar(x, retained_vals, width, label='Retained', color=COLORS['retain'], alpha=0.85)
ax2.bar(x, churned_vals, width, bottom=retained_vals,
        label='Churned', color=COLORS['churn'], alpha=0.85)
ax2.set_xticks(x)
ax2.set_xticklabels(cohort.index)
ax2.set_title('Customer Volume by Tenure Cohort', fontsize=13, fontweight='bold')
ax2.set_ylabel('Number of Customers')
ax2.legend()

plt.tight_layout()
plt.savefig('/home/claude/churn-analysis/dashboard/03_cohort_retention.png',
            dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("✓ Chart 3: Cohort Retention")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 4 – Revenue Impact
# ═══════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 3, figsize=(18, 7))
fig.suptitle('Revenue Impact of Churn',
             fontsize=16, fontweight='bold', color=COLORS['primary'])

# MRR lost vs retained
mrr_churned = df[df['Churn']=='Yes']['MonthlyCharges'].sum()
mrr_retained = df[df['Churn']=='No']['MonthlyCharges'].sum()
wedges, texts, autotexts = axes[0].pie(
    [mrr_retained, mrr_churned],
    labels=['Retained MRR', 'Lost MRR'],
    colors=[COLORS['retain'], COLORS['churn']],
    autopct='%1.1f%%', startangle=90,
    wedgeprops={'edgecolor': 'white', 'linewidth': 2})
for t in autotexts:
    t.set_fontsize(12)
    t.set_fontweight('bold')
    t.set_color('white')
axes[0].set_title(f'MRR Distribution\nLost: ${mrr_churned:,.0f}/mo', fontsize=12, fontweight='bold')

# Avg monthly charges by churn
avg_charges = df.groupby('Churn')['MonthlyCharges'].mean()
bars = axes[1].bar(['Retained', 'Churned'], avg_charges.values,
                   color=[COLORS['retain'], COLORS['churn']],
                   edgecolor='white', linewidth=1.5, width=0.5)
for bar, val in zip(bars, avg_charges.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f'${val:.2f}', ha='center', fontsize=13, fontweight='bold')
axes[1].set_title('Avg Monthly Charges by Status', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Avg Monthly Charges ($)')

# Churn rate by monthly charge band
df['ChargeRange'] = pd.cut(df['MonthlyCharges'],
    bins=[0, 30, 50, 70, 90, 120],
    labels=['<$30', '$30-50', '$50-70', '$70-90', '>$90'])
charge_churn = df.groupby('ChargeRange')['ChurnBinary'].mean() * 100
axes[2].plot(charge_churn.index, charge_churn.values, 'D-',
             color=COLORS['accent3'], linewidth=2.5, markersize=10)
for i, val in enumerate(charge_churn.values):
    axes[2].annotate(f'{val:.1f}%', (i, val), textcoords='offset points',
                     xytext=(0, 10), ha='center', fontsize=10, fontweight='bold')
axes[2].set_title('Churn Rate by Charge Band', fontsize=12, fontweight='bold')
axes[2].set_ylabel('Churn Rate (%)')
axes[2].set_ylim(0, charge_churn.max() * 1.25)

plt.tight_layout()
plt.savefig('/home/claude/churn-analysis/dashboard/04_revenue_impact.png',
            dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("✓ Chart 4: Revenue Impact")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 5 – Heatmap Correlation
# ═══════════════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(14, 8))
fig.suptitle('Feature Correlation with Churn – Risk Heatmap',
             fontsize=16, fontweight='bold', color=COLORS['primary'])

# Encode categoricals simply
encode_map = {
    'Contract': {'Month-to-month': 2, 'One year': 1, 'Two year': 0},
    'InternetService': {'Fiber optic': 2, 'DSL': 1, 'No': 0},
    'PaymentMethod': {'Electronic check': 1, 'Mailed check': 0,
                      'Bank transfer (automatic)': 0, 'Credit card (automatic)': 0},
    'OnlineSecurity': {'No': 1, 'Yes': 0, 'No internet service': 0},
    'TechSupport': {'No': 1, 'Yes': 0, 'No internet service': 0},
    'Partner': {'No': 1, 'Yes': 0},
    'PaperlessBilling': {'Yes': 1, 'No': 0},
}
df_enc = df.copy()
for col, mapping in encode_map.items():
    df_enc[col] = df_enc[col].map(mapping).fillna(0)

cols_for_corr = ['ChurnBinary', 'tenure', 'MonthlyCharges', 'SeniorCitizen',
                 'Contract', 'InternetService', 'PaymentMethod',
                 'OnlineSecurity', 'TechSupport', 'Partner', 'PaperlessBilling']
corr = df_enc[cols_for_corr].corr()

mask = np.zeros_like(corr, dtype=bool)
mask[np.triu_indices_from(mask)] = True

sns.heatmap(corr, ax=ax, mask=mask, annot=True, fmt='.2f',
            cmap='RdYlGn_r', center=0, vmin=-1, vmax=1,
            linewidths=0.5, linecolor='white',
            annot_kws={'size': 10})
ax.set_title('Feature Correlation Matrix', fontsize=13, fontweight='bold', pad=15)

plt.tight_layout()
plt.savefig('/home/claude/churn-analysis/dashboard/05_correlation_heatmap.png',
            dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("✓ Chart 5: Correlation Heatmap")

# ─── Export summary stats ──────────────────────────────────────────────────────
summary = {
    'total_customers': total,
    'churned': int(churned),
    'retained': int(retained),
    'churn_rate': f'{churn_rate:.1%}',
    'avg_monthly_charge_churned': f"${df[df['Churn']=='Yes']['MonthlyCharges'].mean():.2f}",
    'avg_monthly_charge_retained': f"${df[df['Churn']=='No']['MonthlyCharges'].mean():.2f}",
    'mrr_lost_per_month': f"${mrr_churned:,.0f}",
    'top_churn_contract': 'Month-to-month',
    'top_churn_internet': 'Fiber optic',
}
pd.Series(summary).to_csv('/home/claude/churn-analysis/data/summary_stats.csv', header=False)
print("\n✓ Summary stats saved")
print("\nAll charts generated successfully!")
