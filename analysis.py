"""
Healthcare Performance Analysis - Patient Satisfaction Score Analysis
Author: Data Analyst (23f3004131@ds.study.iitm.ac.in)
Date: November 2024

This script analyzes quarterly patient satisfaction scores and compares them
against industry benchmarks to identify trends and areas for improvement.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Patient Satisfaction Score Data - 2024 Quarterly
data = {
    'Quarter': ['Q1', 'Q2', 'Q3', 'Q4'],
    'Satisfaction_Score': [2.14, 6.61, 3.8, 9.74]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate average
average_score = df['Satisfaction_Score'].mean()
industry_target = 4.5

print("=" * 60)
print("HEALTHCARE PERFORMANCE ANALYSIS - PATIENT SATISFACTION")
print("=" * 60)
print(f"\nAnalyst Contact: 23f3004131@ds.study.iitm.ac.in")
print(f"Analysis Date: {datetime.now().strftime('%B %d, %Y')}")
print("\n" + "=" * 60)
print("QUARTERLY PATIENT SATISFACTION SCORES (2024)")
print("=" * 60)
print(df.to_string(index=False))
print("\n" + "=" * 60)
print("KEY METRICS")
print("=" * 60)
print(f"Average Score: {average_score:.2f}")
print(f"Industry Target: {industry_target}")
print(f"Gap to Target: {average_score - industry_target:.2f}")
print(f"Performance Status: {'✓ ABOVE TARGET' if average_score >= industry_target else '✗ BELOW TARGET'}")
print(f"Percentage Above Target: {((average_score - industry_target) / industry_target * 100):.1f}%")

# Statistical Analysis
print("\n" + "=" * 60)
print("STATISTICAL ANALYSIS")
print("=" * 60)
print(f"Minimum Score: {df['Satisfaction_Score'].min():.2f} ({df.loc[df['Satisfaction_Score'].idxmin(), 'Quarter']})")
print(f"Maximum Score: {df['Satisfaction_Score'].max():.2f} ({df.loc[df['Satisfaction_Score'].idxmax(), 'Quarter']})")
print(f"Standard Deviation: {df['Satisfaction_Score'].std():.2f}")
print(f"Variance: {df['Satisfaction_Score'].var():.2f}")

# Quarterly Changes
print("\n" + "=" * 60)
print("QUARTER-OVER-QUARTER CHANGES")
print("=" * 60)
for i in range(1, len(df)):
    change = df.loc[i, 'Satisfaction_Score'] - df.loc[i-1, 'Satisfaction_Score']
    pct_change = (change / df.loc[i-1, 'Satisfaction_Score']) * 100
    print(f"{df.loc[i-1, 'Quarter']} → {df.loc[i, 'Quarter']}: {change:+.2f} points ({pct_change:+.1f}%)")

# Create visualizations
print("\n" + "=" * 60)
print("GENERATING VISUALIZATIONS...")
print("=" * 60)

# Visualization 1: Quarterly Trend with Benchmark
fig, ax = plt.subplots(figsize=(14, 7))
quarters_numeric = np.arange(len(df))

# Plot quarterly scores
ax.plot(quarters_numeric, df['Satisfaction_Score'], marker='o', linewidth=3, 
        markersize=12, color='#2E86AB', label='Actual Score', zorder=3)

# Plot industry target line
ax.axhline(y=industry_target, color='#A23B72', linestyle='--', linewidth=2, 
          label=f'Industry Target ({industry_target})', zorder=2)

# Plot average line
ax.axhline(y=average_score, color='#F18F01', linestyle=':', linewidth=2, 
          label=f'2024 Average ({average_score:.2f})', zorder=2)

# Add value labels on points
for i, (q, score) in enumerate(zip(df['Quarter'], df['Satisfaction_Score'])):
    ax.annotate(f'{score:.2f}', 
                xy=(i, score), 
                xytext=(0, 10), 
                textcoords='offset points',
                ha='center',
                fontsize=11,
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor='#2E86AB', alpha=0.8))

ax.set_xlabel('Quarter', fontsize=13, fontweight='bold')
ax.set_ylabel('Satisfaction Score', fontsize=13, fontweight='bold')
ax.set_title('Patient Satisfaction Score - 2024 Quarterly Trend vs Industry Benchmark', 
            fontsize=15, fontweight='bold', pad=20)
ax.set_xticks(quarters_numeric)
ax.set_xticklabels(df['Quarter'])
ax.legend(loc='upper left', fontsize=11, framealpha=0.9)
ax.grid(True, alpha=0.3)
ax.set_ylim(0, 11)

plt.tight_layout()
plt.savefig('trend_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: trend_analysis.png")
plt.close()

# Visualization 2: Performance Gap Analysis
fig, ax = plt.subplots(figsize=(10, 6))
categories = ['Q1', 'Q2', 'Q3', 'Q4', 'Average']
scores = list(df['Satisfaction_Score']) + [average_score]
gaps = [score - industry_target for score in scores]
colors = ['#E63946' if gap < 0 else '#06D6A0' for gap in gaps]

bars = ax.bar(categories, gaps, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)

# Add value labels
for bar, gap in zip(bars, gaps):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{gap:+.2f}',
            ha='center', va='bottom' if height > 0 else 'top',
            fontsize=11, fontweight='bold')

ax.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax.set_ylabel('Gap from Industry Target (4.5)', fontsize=12, fontweight='bold')
ax.set_xlabel('Period', fontsize=12, fontweight='bold')
ax.set_title('Performance Gap Analysis: Distance from Industry Benchmark', 
            fontsize=14, fontweight='bold', pad=15)
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('gap_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: gap_analysis.png")
plt.close()

# Visualization 3: Score Distribution and Target Comparison
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Box plot
bp = ax1.boxplot([df['Satisfaction_Score']], 
                  labels=['2024 Scores'],
                  patch_artist=True,
                  widths=0.5)
bp['boxes'][0].set_facecolor('#2E86AB')
bp['boxes'][0].set_alpha(0.6)
ax1.axhline(y=industry_target, color='#A23B72', linestyle='--', linewidth=2, 
           label=f'Industry Target ({industry_target})')
ax1.axhline(y=average_score, color='#F18F01', linestyle=':', linewidth=2, 
           label=f'Average ({average_score:.2f})')
ax1.set_ylabel('Satisfaction Score', fontsize=12, fontweight='bold')
ax1.set_title('Score Distribution Analysis', fontsize=13, fontweight='bold')
ax1.legend(fontsize=10)
ax1.grid(True, alpha=0.3, axis='y')

# Comparison bar chart
comparison_data = pd.DataFrame({
    'Metric': ['Current Average', 'Industry Target', 'Best Quarter (Q4)', 'Worst Quarter (Q1)'],
    'Score': [average_score, industry_target, df['Satisfaction_Score'].max(), df['Satisfaction_Score'].min()]
})
bars = ax2.barh(comparison_data['Metric'], comparison_data['Score'], 
               color=['#2E86AB', '#A23B72', '#06D6A0', '#E63946'],
               alpha=0.7, edgecolor='black', linewidth=1.5)

for bar, score in zip(bars, comparison_data['Score']):
    width = bar.get_width()
    ax2.text(width, bar.get_y() + bar.get_height()/2.,
            f' {score:.2f}',
            ha='left', va='center',
            fontsize=11, fontweight='bold')

ax2.set_xlabel('Satisfaction Score', fontsize=12, fontweight='bold')
ax2.set_title('Key Metrics Comparison', fontsize=13, fontweight='bold')
ax2.grid(True, alpha=0.3, axis='x')
ax2.set_xlim(0, 11)

plt.tight_layout()
plt.savefig('distribution_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Saved: distribution_comparison.png")
plt.close()

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
print("All visualizations have been generated successfully!")
print("\nGenerated Files:")
print("  • trend_analysis.png - Quarterly trend with benchmark")
print("  • gap_analysis.png - Performance gap from target")
print("  • distribution_comparison.png - Statistical distribution and comparisons")
