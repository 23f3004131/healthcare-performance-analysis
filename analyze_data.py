import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv('patient_satisfaction_data.csv')

# Calculate the average satisfaction score
average_score = data['satisfaction_score'].mean()
print(f'Average Patient Satisfaction Score: {average_score:.2f}')

# Create the visualization
plt.figure(figsize=(10, 6))
plt.plot(data['quarter'], data['satisfaction_score'], marker='o', linestyle='-', color='b', label='Quarterly Score')
plt.axhline(y=4.5, color='r', linestyle='--', label='Target Benchmark (4.5)')
plt.axhline(y=average_score, color='g', linestyle=':', label=f'Average Score ({average_score:.2f})')

# Add titles and labels
plt.title('Patient Satisfaction Score Trend')
plt.xlabel('Quarter')
plt.ylabel('Satisfaction Score')
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

# Save the chart
plt.savefig('satisfaction_trend.png')

print('Data analysis complete. Visualization saved as satisfaction_trend.png')
