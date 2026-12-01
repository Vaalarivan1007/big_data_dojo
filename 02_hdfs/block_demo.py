import math

def explain_hdfs_storage(file_name, file_size_mb, block_size_mb=128, replication_factor=3):
    total_blocks = math.ceil(file_size_mb / block_size_mb)
    print(f"File: {file_name} ({file_size_mb} MB)")
    print(f"Block Size: {block_size_mb} MB | Replication Factor: {replication_factor}\n")

    remaining_mb = file_size_mb
    for block_num in range(1, total_blocks + 1):
        block_usage = min(block_size_mb, remaining_mb)
        remaining_mb -= block_usage
        print(f"  -> Block {block_num}: uses {block_usage} MB on disk (stored on 3 DataNodes)")

    total_cluster_space = file_size_mb * replication_factor
    print(f"\nTotal Blocks Created: {total_blocks}")
    print(f"Total Physical Space Used Across Cluster: {total_cluster_space} MB")

explain_hdfs_storage("big_sales_archive.csv", 320)