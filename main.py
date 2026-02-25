import json
from datetime import datetime

def load_json(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def iso_to_milliseconds(iso_time):
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)

def process_data_1():
    data = load_json("data-1.json")
    result = []

    for item in data:
        result.append({
            "device_id": item["device_id"],
            "temperature": item["temperature"],
            "pressure": item["pressure"],
            "timestamp": iso_to_milliseconds(item["timestamp"])
        })

    return result

def process_data_2():
    data = load_json("data-2.json")
    result = []

    for item in data:
        result.append({
            "device_id": item["device_id"],
            "temperature": item["temperature"],
            "pressure": item["pressure"],
            "timestamp": item["timestamp"]
        })

    return result

def main():
    combined = process_data_1() + process_data_2()
    print(json.dumps(combined, indent=2))

if __name__ == "__main__":
    main()