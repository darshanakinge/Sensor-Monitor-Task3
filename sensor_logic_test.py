
import csv

INPUT_FILE = "practice-data.csv"
OUTPUT_FILE = "test_results.csv"


def test_sensor_logic(record):

    try:
        value = float(record["value"])
        threshold = float(record["threshold"])

    except (ValueError, TypeError):
        return "INVALID", "Missing or non-numeric value"

    if value < 0:
        return "INVALID", "Negative sensor value"

    elif value > threshold:
        return "ALERT", "Value exceeds threshold"

    else:
        return "NORMAL", "Value within threshold"


def main():

    print("Starting Sensor Logic Testing...")

    results = []

    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            status, message = test_sensor_logic(record)

            results.append({
                "sample_id": record["sample_id"],
                "sensor": record["sensor"],
                "value": record["value"],
                "threshold": record["threshold"],
                "result": status,
                "message": message
            })

    with open(OUTPUT_FILE, "w", newline="") as file:
        fields = [
            "sample_id", "sensor", "value",
            "threshold", "result", "message"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    print("\nSensor Testing Completed!")
    print("Total records:", len(results))
    print("Normal readings:", sum(r["result"] == "NORMAL" for r in results))
    print("Alert readings:", sum(r["result"] == "ALERT" for r in results))
    print("Invalid readings:", sum(r["result"] == "INVALID" for r in results))
    print("\nOutput saved to", OUTPUT_FILE)


if __name__ == "__main__":
    main()
