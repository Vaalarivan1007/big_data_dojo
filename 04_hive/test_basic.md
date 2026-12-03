Step 3: Simple Checkpoint 4 Quiz (Just 3 Baby-Step Questions!)
Once hive_partition_bucket_demo.py runs and you've jotted your notes in 04_hive/NOTES.md, reply with your answers to these 3 simple questions to unlock Lesson 5 (Apache Spark):

Internal vs. External Tables: If you run DROP TABLE sales_data; on an External Hive table, what happens to the underlying CSV file in HDFS vs. an Internal (Managed) table?

Partitioning vs. Bucketing: Between country (4 unique values) and user_id (10 million unique values), which column should you Partition by, and which should you Bucket by?

Hive Metastore: Why do production teams replace Hive's default built-in Derby metastore with MySQL?  
  
ANSWER  
  
Score: 3 / 3 — Checkpoint 4 Passed!

1) Internal vs. External Tables: Spot on. External deletes only metadata (keeping the raw HDFS file safe), while Internal permanently deletes both metadata and the data files.

2) Partitioning vs. Bucketing: Spot on—and just to explicitly lock in the column mapping from the question: Partition by country (low cardinality, 4 unique values) and Bucket by user_id (high cardinality, 10 million unique values, hashed via hash(user_id) % num_buckets).

3) Hive Metastore: Spot on. Embedded Derby allows only a single active session, whereas a Remote MySQL Metastore supports concurrent multi-user queries.
