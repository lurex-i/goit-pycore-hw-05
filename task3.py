import sys
from pathlib import Path
from collections import Counter
from rich.table import Table 
from rich import print as richprint

def parse_log_line(line: str) -> dict:
    try:
        d, t, level, *message = line.split(' ')
    except:
        return {}
    # Collect message from list to string back
    message = ' '.join(message).strip()
    return {"date": d, "time": t, "level": level, "message": message}

def load_logs(file_path: str) -> list:
    with open(file_path, "r") as f:
        return [parse_log_line(line) for line in f if parse_log_line(line)]
    return []

def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda x: x["level"] == level.upper(), logs))
    # another implementation
    # return [ x for x in logs if x["level"] == level.upper()]

def count_logs_by_level(logs: list) -> dict:
    return Counter( [x["level"] for x in logs] )

def display_log_counts(counts: dict):
    table = Table()
    table.add_column("Рівень логування")
    table.add_column("Кількість")
    for key, value in counts.items():
        table.add_row(key, str(value))
    richprint(table)

def display_level_statistic(filtered_log, filter_arg):
    if len(filtered_log):
        print(f"Деталі логів для рівня '{filter_arg.upper()}':")
        for record in filtered_log:
            print(f'{record["date"]} {record["time"]} - {record["message"]}')
    else:
        print(f"Немає записів для рівня '{filter_arg.upper()}':")


def main():
    if len(sys.argv) < 2:
        raise Exception("You should add log file path to the script call.")
    file_path = Path(sys.argv[1])
    if not file_path.is_file():
        raise Exception("Incorrect path or file doesn't exist!")
    filter_arg = sys.argv[2] if len(sys.argv) >= 3 else ""

    log_lines = load_logs(file_path)

    display_log_counts(count_logs_by_level(log_lines))
    if filter_arg:
        filtered_log = filter_logs_by_level(log_lines, filter_arg)
        display_level_statistic(filtered_log, filter_arg)


if __name__ == "__main__":
    main()