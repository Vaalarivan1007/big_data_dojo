Lesson 5 (Checkpoint 5 — Final Core Module!): Apache Spark & RDDs
(Covers 08:39:32 – 10:49:56 in the video)

Open 05_spark/NOTES.md in VS Code (code 05_spark/NOTES.md) and jot down these core concepts:

1. Why Apache Spark Replaced MapReduce
The MapReduce Bottleneck: MapReduce reads from disk and writes intermediate results back to disk after every single step, making iterative processing slow.

Spark's Superpower (In-Memory Processing): Spark processes data directly in RAM (Memory) across worker nodes, running 10x to 100x faster than MapReduce.

Unified Engine: Spark handles Batch Processing (Spark Core / Spark SQL), Real-Time Streaming (Spark Streaming), Machine Learning (MLlib), and Graph Processing (GraphX) in one framework—and supports Python (PySpark), Scala, Java, and SQL.

Important Note: Spark is a processing engine, not a storage system—it reads data from HDFS, cloud buckets (S3/ADLS), or databases.

2. Spark Standalone Architecture (Driver, Cluster Manager, Executors)
Driver Program (The Brain): Runs your main() script, creates the SparkSession / SparkContext, builds the execution plan, and coordinates tasks.

Cluster Manager (The Resource Allocator): Assigns CPU and RAM to your Spark application (can be Standalone, YARN, or Kubernetes).

Worker Nodes & Executors (The Muscle): Worker machines host JVM processes called Executors. Executors run individual tasks in parallel and cache data partitions in RAM.

3. RDDs & Lazy Evaluation (The Heart of Spark)
RDD (Resilient Distributed Dataset): Spark's foundational data structure—an immutable (read-only), partitioned collection of records spread across worker nodes.

Why "Resilient" (Fault-Tolerant)? If a Worker Node crashes and loses an RDD partition in RAM, Spark doesn't need 3x disk copies like HDFS. Instead, it checks the Lineage Graph (DAG — Directed Acyclic Graph)—the recipe of steps used to create that RDD—and automatically recomputes only the lost partition on another node.

Transformations vs. Actions (Lazy Evaluation):

Transformations (map, filter, flatMap, reduceByKey): Create a new RDD from an existing one. They are LAZY—Spark only records them in the DAG without computing anything yet.

Actions (collect, count, take, saveAsTextFile): Trigger actual execution across the cluster and return a result to the Driver or write to storage.