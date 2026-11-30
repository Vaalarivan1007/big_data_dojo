import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATASETS = ROOT / "datasets"
RANDOM = random.Random(42)

FIRST_NAMES = [
    "Aarav", "Aditi", "Ananya", "Arjun", "Diya", "Ishaan", "Kavya", "Meera",
    "Neha", "Rohan", "Sanjay", "Sneha", "Vikram", "Zoya", "Priya", "Rahul",
]
LAST_NAMES = [
    "Iyer", "Sharma", "Patel", "Rao", "Kumar", "Singh", "Nair", "Das",
    "Reddy", "Mehta", "Joshi", "Gupta",
]
COUNTRIES = ["India", "United States", "United Kingdom", "Singapore", "Australia"]
PLATFORMS = ["Amazon", "Flipkart", "eBay"]
CITIES = ["Chennai", "Delhi", "Mumbai", "Bangalore"]
ENDPOINTS = [
    "/",
    "/products",
    "/products/search",
    "/cart",
    "/checkout",
    "/api/orders",
    "/api/users",
    "/account/login",
    "/images/banner.jpg",
]
STATUSES = [200, 200, 200, 200, 404, 500]


def write_users(path):
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["user_id", "name", "phone", "country"])
        for user_id in range(1, 501):
            name = "{} {}".format(
                RANDOM.choice(FIRST_NAMES), RANDOM.choice(LAST_NAMES)
            )
            phone = "+91-{:05d}-{:05d}".format(
                RANDOM.randint(10000, 99999), RANDOM.randint(10000, 99999)
            )
            writer.writerow(
                [user_id, name, phone, RANDOM.choice(COUNTRIES)]
            )


def write_sales(path):
    start = datetime(2025, 1, 1)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(
            ["order_id", "user_id", "platform", "city", "amount", "order_date"]
        )
        for order_id in range(1, 5001):
            order_date = start + timedelta(
                days=RANDOM.randrange(365),
                seconds=RANDOM.randrange(24 * 60 * 60),
            )
            writer.writerow(
                [
                    order_id,
                    RANDOM.randint(1, 500),
                    RANDOM.choice(PLATFORMS),
                    RANDOM.choice(CITIES),
                    "{:.2f}".format(RANDOM.uniform(99, 49999)),
                    order_date.strftime("%Y-%m-%d %H:%M:%S"),
                ]
            )


def write_logs(path):
    start = datetime(2025, 1, 1)
    with path.open("w", encoding="utf-8", newline="\n") as output:
        for _ in range(1000):
            timestamp = start + timedelta(
                days=RANDOM.randrange(365),
                seconds=RANDOM.randrange(24 * 60 * 60),
            )
            method = RANDOM.choices(
                ["GET", "POST", "PUT", "DELETE"], weights=[72, 20, 6, 2]
            )[0]
            status = RANDOM.choice(STATUSES)
            size = RANDOM.randint(0, 12000)
            user_id = RANDOM.randint(1, 500)
            output.write(
                '192.168.1.{} - - [{}] "{} {} HTTP/1.1" {} {} '
                '"user_id={}"\n'.format(
                    RANDOM.randint(2, 254),
                    timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000"),
                    method,
                    RANDOM.choice(ENDPOINTS),
                    status,
                    size,
                    user_id,
                )
            )


def main():
    DATASETS.mkdir(parents=True, exist_ok=True)
    write_users(DATASETS / "users_profile.csv")
    write_sales(DATASETS / "ecommerce_sales.csv")
    write_logs(DATASETS / "server_logs.txt")
    print("Created 500 users, 5,000 sales, and 1,000 server log lines in datasets/.")


if __name__ == "__main__":
    main()
