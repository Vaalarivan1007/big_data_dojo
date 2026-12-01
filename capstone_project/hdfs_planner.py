@'
import math
from pathlib import Path

def plan_lakehouse_storage(datasets_dir="datasets", block_size_mb=128, rf=3):
    print("=== Omnichannel Lakehouse: HDFS Storage & Block Plan ===\n")
    for file_path in sorted(Path(datasets_dir).iterdir()):
        if file_path.is_file():
            size_mb = round(file_path.stat().st_size / (1024 * 1024), 4)
            logical_blocks = max(1, math.ceil(size_mb / block_size_mb))
            physical_replicas = logical_blocks * rf
            print(f"Dataset: {file_path.name}")
            print(f"  Raw Size: {size_mb} MB | Logical Blocks: {logical_blocks} | Total Replicas (RF={rf}): {physical_replicas}\n")

if __name__ == "__main__":
    plan_lakehouse_storage()
'@ | Out-File -FilePath capstone_project/hdfs_planner.py -Encoding utf8

python capstone_project/hdfs_planner.py