# Checkpoint 2: HDFS

## HDFS, explained simply

Think of a very large book that is too big for one shelf. HDFS cuts the book into blocks and stores copies of those blocks on different computers. If one computer breaks, another copy can still be read.

HDFS is Hadoop's distributed file system. It is designed for large files and high-throughput batch work, not for lots of tiny files or fast random edits.

## Architecture

- **NameNode:** keeps the directory tree and remembers which blocks live on which DataNodes. It stores metadata, not the file contents.
- **DataNodes:** store the actual blocks and send health reports to the NameNode.
- **Client:** asks the NameNode where blocks are, then reads or writes blocks with DataNodes.
- **Replication:** stores extra block copies across nodes for fault tolerance.

The NameNode is important, so production clusters protect its metadata and configure high availability. HDFS permissions and network security also matter.

## Essential HDFS commands

Run these where Hadoop is installed and configured. The `hdfs dfs` commands resemble familiar file commands:

```text
hdfs dfs -ls /
hdfs dfs -mkdir -p /user/student/input
hdfs dfs -put local-file.csv /user/student/input/
hdfs dfs -cat /user/student/input/local-file.csv
hdfs dfs -du -h /user/student/input
hdfs dfs -get /user/student/input/local-file.csv .
hdfs dfs -rm /user/student/input/local-file.csv
```

The final command deletes a remote file. Check its path before using it. In this local playground Hadoop is a learning topic; it is not installed just by creating this folder.

## Good habits

- Store fewer, larger files rather than millions of tiny files.
- Set replication based on reliability needs and available storage.
- Use `-ls`, `-du`, and small samples before copying or deleting.
- Separate raw, cleaned, and curated paths.
- HDFS command paths and local PowerShell paths are different namespaces.
