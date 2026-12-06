"""Summarize failed logons in the synthetic SOC lab CSV.

Run: python analyze_logs.py
This script is educational and does not replace a SIEM or investigation.
"""
import csv
from collections import Counter
from pathlib import Path

LOG_FILE = Path(__file__).parent / "sample_logs" / "windows_security_events.csv"


def main():
    failed_by_ip = Counter()
    total_events = 0

    with LOG_FILE.open("r", newline="", encoding="utf-8") as handle:
        for event in csv.DictReader(handle):
            total_events += 1
            if event.get("event_id") == "4625" or event.get("outcome", "").lower() == "failure":
                failed_by_ip[event.get("source_ip", "unknown")] += 1

    print(f"Events reviewed: {total_events}")
    print("\nFailed logons by source IP:")
    if not failed_by_ip:
        print("No failed logons found.")
        return

    for ip, count in failed_by_ip.most_common():
        print(f"- {ip}: {count}")

    print("\nTriage note:")
    for ip, count in failed_by_ip.items():
        if count >= 3:
            print(f"- Review {ip}: {count} failed logons may warrant investigation.")


if __name__ == "__main__":
    main()
