import csv
import shutil
from pathlib import Path

WAREHOUSE_DIR = Path("04_hive/mock_hive_warehouse/ecommerce_sales")
NUM_BUCKETS = 4  # Must be a power of 2 (2^2 = 4)

def build_partitioned_bucketed_table(csv_path):
    if WAREHOUSE_DIR.exists():
        shutil.rmtree(WAREHOUSE_DIR)

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # 1. Partition folder by low-cardinality column: city
            part_dir = WAREHOUSE_DIR / f"city={row['city']}"
            part_dir.mkdir(parents=True, exist_ok=True)

            # 2. Hash high-cardinality column (user_id) into 4 buckets
            bucket_id = int(row["user_id"]) % NUM_BUCKETS
            bucket_file = part_dir / f"bucket_0000{bucket_id}.csv"

            write_header = not bucket_file.exists()
            with open(bucket_file, "a", newline="", encoding="utf-8") as bf:
                writer = csv.DictWriter(bf, fieldnames=reader.fieldnames)
                if write_header:
                    writer.writeheader()
                writer.writerow(row)

    print("=== Hive Warehouse Directory Tree Created ===")
    for folder in sorted(WAREHOUSE_DIR.iterdir()):
        files = [f.name for f in sorted(folder.iterdir())]
        print(f"  Partition: {folder.name} -> {files}")

if __name__ == "__main__":
    build_partitioned_bucketed_table("datasets/ecommerce_sales.csv")