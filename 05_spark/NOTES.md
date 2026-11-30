# Checkpoint 5: Apache Spark

## Spark, explained simply

Spark is a team of computers doing data work together. Instead of asking one computer to read and transform every record, Spark divides the work into tasks and runs them across worker machines.

Spark can process batch data and streaming data. Its DataFrame API describes structured data using named columns and a schema.

## Architecture

- **Driver:** runs the application, builds the plan, and coordinates work.
- **Cluster manager:** assigns resources (for example, YARN or Kubernetes).
- **Executors:** run tasks and may cache data.
- **Jobs, stages, tasks:** an action starts a job; shuffles divide work into stages; tasks process partitions.
- **Transformations** (such as `filter` and `select`) are usually lazy. **Actions** (such as `count` or `write`) make Spark execute the plan.

In this playground, PySpark can run locally for learning. A local run is not the same thing as a production cluster.

## Essential PySpark example

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("dojo").getOrCreate()
sales = spark.read.option("header", True).csv("datasets/ecommerce_sales.csv")
sales.printSchema()
sales.select("platform", "amount").show(5)
sales.groupBy("platform").count().show()
spark.stop()
```

## Essential commands

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip show pyspark
python .\your_spark_job.py
```

Spark CLI in an installed/configured environment:

```text
pyspark
spark-submit --master local[*] your_spark_job.py
```

## Performance habits

- Read only needed columns and filter early.
- Avoid collecting a large distributed DataFrame to the driver's memory.
- Watch for skew and unnecessary shuffles; joins and groupings often shuffle.
- Cache only data reused enough to justify the memory.
- Choose partition counts thoughtfully and inspect the execution plan.
- Prefer Parquet or ORC for repeated analytical reads; keep raw source data too.
