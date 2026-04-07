import time
import sys
import os
from pyspark.sql import SparkSession
import pyspark.sql.functions as F

# Получаем метку запуска (например, "1_node" или "3_nodes")
run_label = sys.argv[1] if len(sys.argv) > 1 else "unknown"

spark = SparkSession.builder.appName(f"TaxiAnalysis_{run_label}").getOrCreate()

# --- ШАГ 6: ОПТИМИЗАЦИЯ ---
# 1. Загрузка с кэшированием
t0 = time.time()
df = spark.read.csv("hdfs://namenode:9000/user/data/dataset.csv", header=True, inferSchema=True)
df.cache() 
df.count() # Force action
load_time = time.time() - t0

# 2. Обработка с репартиционированием (оптимизация параллелизма)
t1 = time.time()
# Делим данные на 6 частей для равномерной загрузки всех нод
df_optimized = df.repartition(6) 

results = df_optimized.groupBy("Type_of_Cab") \
    .agg(F.avg("Trip_Distance").alias("avg_dist")) \
    .orderBy(F.desc("avg_dist"))

results.collect() # Выполняем вычисления
proc_time = time.time() - t1

# Сохраняем метрики в файл (дописываем в конец)
metrics_file = "/app/metrics.csv"
file_exists = os.path.isfile(metrics_file)

with open(metrics_file, "a") as f:
    if not file_exists:
        f.write("label,load_time,proc_time\n")
    f.write(f"{run_label},{load_time:.2f},{proc_time:.2f}\n")

print(f">>> FINISHED {run_label}: Load={load_time:.2f}s, Proc={proc_time:.2f}s")
spark.stop()