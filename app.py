import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from IPython.display import display, HTML

insurance_df = pd.read_csv('insurance.csv')
for col in ['age', 'bmi', 'children', 'charges']:
    insurance_df[col] = pd.to_numeric(insurance_df[col], errors='coerce')

summary_df = pd.DataFrame({
    'Metric': ['Records', 'Average Age', 'Average BMI', 'Average Children', 'Average Charges', 'Smoker Rate'],
    'Value': [
        len(insurance_df),
        round(insurance_df['age'].mean(), 1),
        round(insurance_df['bmi'].mean(), 1),
        round(insurance_df['children'].mean(), 1),
        round(insurance_df['charges'].mean(), 2),
        round((insurance_df['smoker'].eq('yes').mean()) * 100, 1)
    ]
})

region_df = insurance_df.groupby('region', as_index=False).agg(
    avg_charges=('charges', 'mean'),
    avg_bmi=('bmi', 'mean'),
    count=('charges', 'size')
).sort_values('avg_charges', ascending=False)

smoker_df = insurance_df.groupby('smoker', as_index=False).agg(avg_charges=('charges', 'mean'), count=('charges', 'size'))

sns.set_theme(style='whitegrid')
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.1])

ax1 = fig.add_subplot(gs[0, 0])
sns.barplot(data=region_df, x='region', y='avg_charges', hue='region', palette='Blues_r', legend=False, ax=ax1)
ax1.set_title('Average Charges by Region')
ax1.set_xlabel('Region')
ax1.set_ylabel('Average Charges')
ax1.tick_params(axis='x', rotation=20)

ax2 = fig.add_subplot(gs[0, 1])
sns.barplot(data=smoker_df, x='smoker', y='avg_charges', hue='smoker', palette='Set2', legend=False, ax=ax2)
ax2.set_title('Average Charges by Smoker Status')
ax2.set_xlabel('Smoker')
ax2.set_ylabel('Average Charges')

ax3 = fig.add_subplot(gs[1, 0])
sns.scatterplot(data=insurance_df, x='bmi', y='charges', hue='smoker', style='sex', alpha=0.85, ax=ax3)
ax3.set_title('BMI vs Charges')
ax3.set_xlabel('BMI')
ax3.set_ylabel('Charges')

ax4 = fig.add_subplot(gs[1, 1])
sns.histplot(data=insurance_df, x='charges', hue='smoker', kde=True, element='step', stat='density', common_norm=False, ax=ax4)
ax4.set_title('Charges Distribution by Smoker Status')
ax4.set_xlabel('Charges')
ax4.set_ylabel('Density')

plt.tight_layout()
plt.show()

summary_html = '\n'.join([
    '<div style="font-family: Arial, sans-serif; padding: 18px; background: #f7f9fc; border: 1px solid #e5eaf2; border-radius: 14px;">',
    '  <h2 style="margin: 0 0 8px 0; color: #1f2937;">Insurance Analytics Dashboard</h2>',
    '  <p style="margin: 0 0 16px 0; color: #4b5563;">A concise executive view of the insurance dataset with key business drivers and cost patterns.</p>',
    '  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px;">',
    '    <div style="background: white; padding: 14px; border-radius: 12px; border: 1px solid #e5e7eb;"><div style="color:#6b7280; font-size: 13px;">Records</div><div style="font-size: 24px; font-weight: 700;">' + str(len(insurance_df)) + '</div></div>',
    '    <div style="background: white; padding: 14px; border-radius: 12px; border: 1px solid #e5e7eb;"><div style="color:#6b7280; font-size: 13px;">Avg Charges</div><div style="font-size: 24px; font-weight: 700;">' + str(round(insurance_df['charges'].mean(), 2)) + '</div></div>',
    '    <div style="background: white; padding: 14px; border-radius: 12px; border: 1px solid #e5e7eb;"><div style="color:#6b7280; font-size: 13px;">Smoker Rate</div><div style="font-size: 24px; font-weight: 700;">' + str(round((insurance_df['smoker'].eq('yes').mean()) * 100, 1)) + '%</div></div>',
    '  </div>',
    '  <div style="margin-top: 14px; color: #374151; line-height: 1.5;"><strong>Key takeaway:</strong> smokers show materially higher average charges, and BMI has a visible positive relationship with cost.</div>',
    '</div>'
])

display(HTML(summary_html))