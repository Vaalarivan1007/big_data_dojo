import re
from collections import defaultdict
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parents[1] / "datasets" / "server_logs.txt"
LOG_PATTERN = re.compile(
    r'^\S+ \S+ \S+ \[[^\]]+\] "[A-Z]+ (?P<endpoint>\S+) HTTP/1\.1" '
    r'(?P<status_code>\d{3}) \d+ "user_id=\d+"$'
)


def map_logs(log_path):
    pairs = []
    with Path(log_path).open("r", encoding="utf-8") as log_file:
        for line_number, line in enumerate(log_file, start=1):
            match = LOG_PATTERN.match(line.rstrip("\r\n"))
            if match is None:
                raise ValueError(
                    "Malformed access log at line {}: {}".format(
                        line_number, line.rstrip("\r\n")
                    )
                )
            pairs.append((match.group("status_code"), 1))
            pairs.append((match.group("endpoint"), 1))
    return pairs


def shuffle_and_sort(pairs):
    grouped = defaultdict(list)
    for key, value in pairs:
        grouped[key].append(value)
    return dict(sorted(grouped.items()))


def reduce_logs(grouped):
    totals = {key: sum(values) for key, values in grouped.items()}
    status_totals = {
        key: count for key, count in totals.items() if key.isdigit()
    }
    endpoint_totals = {
        key: count for key, count in totals.items() if key.startswith("/")
    }
    total_requests = sum(status_totals.values())
    error_requests = status_totals.get("404", 0) + status_totals.get("500", 0)
    error_rate = (error_requests / total_requests * 100) if total_requests else 0

    print("=== Omnichannel Lakehouse: Log MapReduce Summary ===")
    print("HTTP status counts:")
    for status, count in status_totals.items():
        print("  {}: {}".format(status, count))
    print("Endpoint traffic counts:")
    for endpoint, count in endpoint_totals.items():
        print("  {}: {}".format(endpoint, count))
    print("Total requests: {}".format(total_requests))
    print("Error rate (404 + 500): {:.2f}%".format(error_rate))
    return totals


if __name__ == "__main__":
    mapped_pairs = map_logs(LOG_PATH)
    grouped_values = shuffle_and_sort(mapped_pairs)
    reduce_logs(grouped_values)