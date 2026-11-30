# Advanced Test: Spark

1. A Spark job runs out of driver memory after calling `collect()` on a large result. How would you change the data flow and still produce the required output?
2. A join has one task that runs much longer than all others. How would you inspect for skew and choose a mitigation without blindly increasing the number of partitions?
3. A repeatedly reused DataFrame makes a workflow slower after caching. How would you evaluate cache placement, memory pressure, and the query plan?
