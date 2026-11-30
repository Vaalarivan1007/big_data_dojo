# Advanced Test: HDFS

1. A DataNode fails while a large input file is being read. Explain how HDFS can continue serving the file and what cluster signals you would inspect.
2. A daily ingest creates 300,000 tiny files and Hive queries slow down. What HDFS layout or compaction strategy would you propose, and what trade-offs would you test?
3. The NameNode reports low remaining space even though DataNode disks look mostly free. How would you investigate replication, block placement, quotas, and reported capacity?
