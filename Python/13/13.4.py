from datetime import datetime

path = "Python/13/demo/13.4 log.txt"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"Log entry: {timestamp}\n")
except FileNotFoundError:
    print(f"File was not found")