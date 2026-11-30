# Checkpoint 1: Foundations

## Big data, explained simply

Imagine one tiny notebook of shop orders. A normal computer can read it easily. Now imagine millions of notebooks arriving every second. Big data is about storing, processing, and learning from data that is too large, too fast, or too varied for one ordinary machine to handle comfortably.

The familiar ideas still apply: collect data, keep it safe, clean it, ask questions, and share useful results. Big-data tools spread work across multiple computers so they can work together.

## The basic architecture

1. **Sources:** apps, shops, sensors, and server logs create data.
2. **Storage:** files or databases keep the data.
3. **Processing:** programs clean, combine, and summarize it.
4. **Query and serving:** analysts or applications read the results.
5. **Operations:** Git tracks code changes; monitoring helps spot failures.

In this course, CSV and text files are our first tiny data lake. Later, Hadoop and Spark will help us work with larger data. A data lakehouse combines flexible file storage with organized tables and reliable query behavior.

## Important baby steps

- A **row** is one record; a **column** is one kind of fact.
- A **schema** describes column names and data types.
- **Batch** means processing a collected group of records.
- **Streaming** means processing records as they arrive.
- **ETL** means extract, transform, load. **ELT** loads first, then transforms.
- Keep raw data unchanged when possible; write cleaned data to a separate location.
- Never assume a CSV value is numeric just because it looks like a number.

## Essential commands

PowerShell:

```powershell
Get-Location
Get-ChildItem
python --version
python generate_data.py
Get-Content .\datasets\server_logs.txt -TotalCount 5
```

Git:

```powershell
git status
git branch
git log --oneline
git add .\generate_data.py
git commit -m "feat: add sample data generator"
```

Python:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pandas pyspark
```

The project generator uses only Python's standard library. The generated `datasets/` files are intentionally ignored by Git.
