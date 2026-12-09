import json


data = [{"name": "Alice", "points": 120}, {"name": "Bob", "points": 300}]
with open("example.json", "w") as f:
    json.dump(data, f, indent=4)


try:
    with open("example.json", "r") as f:
        data = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    data = []


sorted_data = sorted(data, key=lambda p: p["points"], reverse=True)


for p in sorted_data:
    print(p["name"], p["points"])