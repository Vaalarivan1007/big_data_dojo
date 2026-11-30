# Checkpoint 3: MapReduce and YARN

## The idea, explained simply

Suppose a class must count every kind of fruit in a huge pile. First, many children sort small handfuls and write little counts (**map**). Then matching fruit counts are brought together and added (**reduce**). MapReduce uses this split-work-and-combine pattern on a cluster.

## MapReduce flow

1. Input files are split into pieces.
2. **Map tasks** turn each record into key-value pairs.
3. The **shuffle and sort** groups values that have the same key.
4. **Reduce tasks** combine each key's values.
5. The result is written to storage, commonly HDFS.

Data-local execution tries to process data near where it is stored. A combiner can reduce network traffic when its operation is safe to combine locally.

## YARN architecture

- **ResourceManager:** overall cluster resource manager.
- **NodeManager:** manages resources and containers on one worker.
- **ApplicationMaster:** coordinates one submitted application.
- **Container:** a reserved bundle of resources where work runs.

## Essential commands

Run in a configured Hadoop environment:

```text
hadoop version
hadoop jar wordcount.jar WordCount /input /output
yarn application -list
yarn application -status application_...
yarn logs -applicationId application_...
hdfs dfs -ls /output
```

MapReduce jobs usually cannot overwrite an existing output directory. Inspect the destination before a rerun; remove only the intended test output if needed.

## Performance and debugging

- Too many tiny input files create scheduling overhead.
- Too few or skewed keys can leave some reducers doing much more work.
- Shuffle traffic can be expensive; combine or compress only where correct.
- Check application status and logs before changing resource settings.
- A failed task may retry; repeated failure usually needs diagnosis, not endless retries.
