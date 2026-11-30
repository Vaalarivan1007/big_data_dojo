# Advanced Test: Hive

1. A query scans every date directory despite filtering for one day. How would you inspect the table definition and query plan to find why partition pruning did not happen?
2. A table has one million partitions and queries have become slower. How would you assess partition cardinality and propose a safer layout?
3. A CSV import shifts values into the wrong columns when fields contain commas and quotes. How would you diagnose the serialization settings and validate a corrected table?
