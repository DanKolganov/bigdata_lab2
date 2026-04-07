FROM python:3.9-slim

# Установка Java (нужна для Spark)
RUN apt-get update && apt-get install -y default-jre procps && apt-get clean

# Установка PySpark
RUN pip install pyspark==3.5.0 pandas numpy

# Рабочая директория
WORKDIR /app

# Команда по умолчанию (просто чтобы контейнер не падал)
CMD ["python3"]