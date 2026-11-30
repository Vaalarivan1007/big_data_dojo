# Checkpoint 4: Hive

## Hive, explained simply

Hive lets us ask SQL-like questions about data stored in files. It is like a librarian: the data may stay in its storage location, while Hive's catalog remembers the table name, columns, and file format.

Hive is useful for analytics and large batch queries. It is not a replacement for a low-latency application database.

## Architecture

- **Client:** sends SQL, often through Beeline.
- **HiveServer2:** accepts sessions and queries.
- **Metastore:** stores table, schema, partition, and storage metadata.
- **Execution engine:** plans and runs work, commonly using Tez or Spark depending on configuration.
- **Storage:** often HDFS or object storage; formats include text, ORC, and Parquet.

## Tables and partitions

- An **external table** points to data managed outside the table lifecycle; dropping the table usually keeps the files.
- A **managed table** is generally managed by Hive, including data lifecycle behavior.
- A **partition** organizes data by a column such as event date, so queries can skip irrelevant directories.
- Partition only on useful, reasonably bounded values. Too many tiny partitions create overhead.

## Essential Beeline commands

Run in an environment configured with Hive:

```text
beeline -u jdbc:hive2://localhost:10000/default
SHOW DATABASES;
CREATE DATABASE dojo;
USE dojo;
SHOW TABLES;
DESCRIBE sales;
SELECT platform, COUNT(*) FROM sales GROUP BY platform;
EXPLAIN SELECT * FROM sales WHERE order_date >= '2025-01-01';
```

Hive configuration and server availability vary by installation. These commands do not run in ordinary PowerShell unless Hive and its services are configured.

## Query habits

- Select only the columns needed.
- Filter on partition columns where appropriate.
- Prefer columnar formats such as ORC or Parquet for analytical workloads.
- Check the plan with `EXPLAIN`.
- Use explicit schemas and validate data before loading it.
