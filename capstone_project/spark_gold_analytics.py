from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

def run_capstone_gold_pipeline():
    spark = (
        SparkSession.builder
        .appName("Omnichannel_Lakehouse_Gold_Capstone")
        .master("local[*]")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")

    # 1. Ingest Bronze/Silver Lakehouse datasets into distributed DataFrames
    sales_df = spark.read.csv("datasets/ecommerce_sales.csv", header=True, inferSchema=True)
    users_df = spark.read.csv("datasets/users_profile.csv", header=True, inferSchema=True)

    # 2. Transformations (Lazy DAG): Enrich orders with user demographics & compute Gold KPIs
    gold_kpis_df = (
        sales_df.join(users_df, on="user_id", how="inner")
        .groupBy("city", "platform")
        .agg(
            F.count("order_id").alias("total_orders"),
            F.round(F.sum("amount"), 2).alias("gross_revenue"),
            F.round(F.avg("amount"), 2).alias("avg_order_value"),
        )
        .orderBy("city", F.desc("gross_revenue"))
    )

    # 3. Action: Materialize Gold report & export Parquet cleanly on Windows
    print("=== Omnichannel Lakehouse: Gold Layer City x Platform KPIs ===")
    gold_kpis_df.show(15, truncate=False)

    out_dir = Path("capstone_project/lakehouse_gold_parquet")
    out_dir.mkdir(parents=True, exist_ok=True)
    gold_kpis_df.toPandas().to_parquet(out_dir / "gold_kpis.parquet", index=False)
    print(f"[Success] Gold Parquet dataset written to {out_dir / 'gold_kpis.parquet'}")

    spark.stop()

if __name__ == "__main__":
    run_capstone_gold_pipeline()