# Omnichannel E-Commerce & Log Telemetry Lakehouse

## Project goal

Build a small, end-to-end lakehouse that brings together customer profiles, orders from multiple commerce platforms, and web access logs. We will learn one layer at a time and apply each checkpoint on its own Git feature branch.

The sample generator in the repository creates local CSV and text inputs. Generated data stays out of Git because `datasets/` is ignored. Never place real customer or production data in this learning project.

## Five stages

| Checkpoint | Feature branch | Stage and outcome |
|---|---|---|
| 1 — Foundations | `feat/checkpoint-1` | Inspect schemas and data quality; define raw, cleaned, and curated layers; document metrics and source assumptions. |
| 2 — HDFS | `feat/checkpoint-2` | Design a distributed landing layout; load sample files into HDFS; explore replication, directories, and safe file operations. |
| [x] 3 — MapReduce/YARN | `feat/checkpoint-3` | Completed the local MapReduce exercises, including `log_mapreduce.py` for HTTP status and endpoint counts with an error-rate summary. YARN cluster submission and application-log inspection remain unverified until a configured cluster is available. |
| 4 — Hive | `feat/checkpoint-4` | Define catalog tables over the lake data; partition analytical tables by date; query platform, city, and error-rate metrics. |
| 5 — Spark | `feat/checkpoint-5` | Build a PySpark ETL pipeline to validate, join, and aggregate profiles, sales, and logs into curated columnar outputs. |

Each stage builds on the previous stage while remaining a focused learning increment. We will adapt the design as concepts are learned rather than pretending a laptop is a production cluster.

### Checkpoint 3 log aggregation

`log_mapreduce.py` parses the Apache-style access records in `datasets/server_logs.txt`. Its mapper emits one `(status_code, 1)` and one `(endpoint, 1)` pair per request, the shuffle-and-sort step groups values by alphabetically sorted keys, and the reducer reports status counts, endpoint traffic, total requests, and the percentage of requests returning HTTP 404 or 500. This is a local Python MapReduce exercise; it does not submit a job to YARN.

## Suggested Git rhythm

At each checkpoint, first inspect the repository, create its feature branch, make a small change, inspect the diff, and commit. After review and tests, merge the feature branch into `main`.

```powershell
git status
git checkout main
git pull
git checkout -b feat/checkpoint-1
# edit, run the checkpoint exercise, and inspect
git status
git diff
git add .
git commit -m "feat: complete checkpoint 1 foundations"
git checkout main
git merge feat/checkpoint-1
```

For a local-only course with no remote, skip `git pull`. Do not merge until the checkpoint work is understood and verified. Repeat with the next branch name at each stage.

## Final learning outcome

The finished project will provide a repeatable path from raw omnichannel data to queryable, validated analytics, plus practice with storage, distributed processing, SQL, Spark, and Git collaboration habits.
