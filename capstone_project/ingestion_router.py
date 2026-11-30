import os
from pathlib import Path

RAW_DIR = Path("datasets")


def classify_and_route(file_path: Path) -> dict:
    size_kb = round(file_path.stat().st_size / 1024, 2)
    ext = file_path.suffix.lower()

    if ext == ".csv":
        return {
            "file": file_path.name,
            "size_kb": size_kb,
            "data_variety": "Structured (Tabular)",
            "recommended_tool": "Apache Sqoop (Batch RDBMS Ingestion)",
            "target_zone": "/lakehouse/raw/structured/",
        }
    elif ext in {".txt", ".log", ".json"}:
        return {
            "file": file_path.name,
            "size_kb": size_kb,
            "data_variety": "Semi-Structured (Event Stream)",
            "recommended_tool": "Apache Flume / Kafka (Streaming Ingestion)",
            "target_zone": "/lakehouse/raw/streaming_logs/",
        }
    else:
        return {
            "file": file_path.name,
            "size_kb": size_kb,
            "data_variety": "Unstructured",
            "recommended_tool": "Direct HDFS Put / Object Store",
            "target_zone": "/lakehouse/raw/unstructured/",
        }


if __name__ == "__main__":
    print("=== Omnichannel Lakehouse: Checkpoint 1 Ingestion Router ===\n")
    for item in sorted(RAW_DIR.iterdir()):
        if item.is_file():
            route = classify_and_route(item)
            print(f"File: {route['file']} ({route['size_kb']} KB)")
            print(f"  -> Variety : {route['data_variety']}")
            print(f"  -> Pipeline: {route['recommended_tool']}")
            print(f"  -> Target  : {route['target_zone']}\n")
