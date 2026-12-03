import csv
import shutil
from pathlib import Path

LAKEHOUSE_GOLD_DIR = Path("capstone_project/lakehouse_warehouse/sales_partitioned_bucketed")
NUM_BUCKETS = 4  # 2^2 buckets

HIVE_DDL = """
CREATE EXTERNAL TABLE IF NOT EXISTS omnichannel_sales (
    order_id INT,
    user_id INT,
    platform STRING,
    amount DOUBLE,
    order_date STRING
)
PARTITIONED BY (city STRING)
CLUSTERED BY (user_id) INTO 4 BUCKETS
STORED AS ORC
LOCATION '/lakehouse/gold/omnichannel_sales';
"""

def build_warehouse(csv_path="datasets/ecommerce_sales.csv"):
    if LAKEHOUSE_GOLD_DIR.exists():
        shutil.rmtree(LAKEHOUSE_GOLD_DIR)

    row_count = 0
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            part_dir = LAKEHOUSE_GOLD_DIR / f"city={row['city']}"
            part_dir.mkdir(parents=True, exist_ok=True)

            bucket_id = int(row["user_id"]) % NUM_BUCKETS
            bucket_file = part_dir / f"bucket_0000{bucket_id}.csv"

            write_header = not bucket_file.exists()
            with open(bucket_file, "a", newline="", encoding="utf-8") as bf:
                writer = csv.DictWriter(bf, fieldnames=reader.fieldnames)
                if write_header:
                    writer.writeheader()
                writer.writerow(row)
            row_count += 1

    print(f"=== Omnichannel Lakehouse: Built {row_count} rows into Partitioned/Bucketed Storage ===")
    print(HIVE_DDL.strip())

if __name__ == "__main__":
    build_warehouse()