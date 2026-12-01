Simple Checkpoint 2 Quiz (Just 3 Baby-Step Questions!)
Take your time reading your notes, run block_demo.py, and reply with your answers to these 3 simple questions:

NameNode vs. DataNode: Which daemon stores the actual 128 MB data blocks, and which daemon only stores the Metadata (file names and block locations) in RAM?

Block Math: If you upload a 300 MB file into HDFS with the default 128 MB block size and Replication Factor = 3:

How many blocks are created?

How big is the last block?

How much total storage space (in MB) does it take across the whole cluster?

Secondary NameNode: True or False — "If the NameNode crashes, the Secondary NameNode immediately takes over as the new Master." Why?  
  
ANSWERES  
  
1) Spot on. DataNodes store the actual data blocks; NameNode stores only the metadata in RAM.

2) Watch one key distinction in (a):

(a) Logical Blocks vs. Physical Block Replicas: A 300 MB file is split into 3 logical blocks (128 MB + 128 MB + 44 MB), which become 9 physical block copies across the cluster after Replication Factor = 3.

(b) 44 MB — Exact!

(c) 900 MB — Exact!

3) Spot on. False—the Secondary NameNode is just a checkpointing helper that periodically merges fsimage and edits, not a live failover backup.
