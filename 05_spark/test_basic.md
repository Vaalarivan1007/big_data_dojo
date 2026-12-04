Step 3: Simple Checkpoint 5 Quiz (Just 3 Baby-Step Questions!)
Once PySpark prints the joined Country × Platform table and you've jotted down your notes in 05_spark/NOTES.md, reply with your answers to these 3 simple questions:

Speed Advantage: Why is Apache Spark 10x to 100x faster than traditional Hadoop MapReduce for multi-step data pipelines?

Lazy Evaluation: What is the difference between a Spark Transformation (like filter or map) and a Spark Action (like count or show), and when does Spark actually execute your code?

Fault Tolerance (RDD Lineage): Unlike HDFS, Spark does not replicate RDD partitions 3 times on disk. If a Worker Node crashes mid-job and loses its RAM partition, how does Spark recover that lost data?  
  
ANSWER:  
  
Score: 3 / 3 — Checkpoint 5 Passed! You have completed all 5 core modules of the Big Data Engineering curriculum!

Your understanding of Spark's execution engine is spot-on:

1) In-Memory Speed: Exact. Avoiding repeated disk read/write cycles between steps by keeping intermediate data in worker RAM makes Spark 10x–100x faster than MapReduce.

2) Lazy Evaluation (Transformations vs. Actions): Exact—Transformations build the DAG lazily without computing anything, and Actions trigger actual execution (returning results either to the Driver via collect()/count() or writing them out to storage via saveAsTextFile()/write.parquet()).

3) Lineage Fault Tolerance: Exact. Spark uses the RDD's DAG lineage graph to recompute only the lost partition on another worker node without needing 3x disk replication.
  
