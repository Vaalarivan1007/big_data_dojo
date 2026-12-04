from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# 1. Initialize the Driver's entry point: SparkSession
spark = SparkSession.builder \
    .appName("Checkpoint5_Spark_Intro") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# 2. Read CSVs into distributed Spark DataFrames (Lazy Transformations)
sales_df = spark.read.csv("datasets/ecommerce_sales.csv", header=True, inferSchema=True)
users_df = spark.read.csv("datasets/users_profile.csv", header=True, inferSchema=True)

# 3. Transformation: Join sales with user profiles and aggregate revenue by Country & Platform
summary_df = (
    sales_df.join(users_df, on="user_id", how="inner")
    .groupBy("country", "platform")
    .agg(
        F.count("order_id").alias("total_orders"),
        F.round(F.sum("amount"), 2).alias("total_revenue")
    )
    .orderBy("country", F.desc("total_revenue"))
)

# 4. Action: Trigger execution and display results
print("=== PySpark In-Memory Join & Aggregation Result ===")
summary_df.show(12, truncate=False)

spark.stop()