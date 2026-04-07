import pandas as pd
import matplotlib.pyplot as plt

# Читаем собранные данные
df = pd.read_csv('metrics.csv')

# Настройка графиков
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# График 1: Loading Time
ax1.bar(df['label'], df['load_time'], color=['skyblue', 'orange'])
ax1.set_title('Data Loading Time (HDFS)')
ax1.set_ylabel('Seconds (lower is better)')

# График 2: Processing Time
ax2.bar(df['label'], df['proc_time'], color=['skyblue', 'orange'])
ax2.set_title('Processing Time (Aggregation)')
ax2.set_ylabel('Seconds (lower is better)')

plt.tight_layout()
plt.savefig('comparison_results.png')
plt.show()