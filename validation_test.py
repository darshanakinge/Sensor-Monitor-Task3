
import csv
from sensor_logic_test import test_sensor_logic

# Three validation cases
test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "record": {
            "value": "42",
            "threshold": "60"
        },
        "expected": "NORMAL",
        "evidence": "Value 42 is below threshold 60"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "record": {
            "value": "",
            "threshold": "60"
        },
        "expected": "INVALID",
        "evidence": "Sensor value is empty"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "record": {
            "value": "87",
            "threshold": "48"
        },
        "expected": "ALERT",
        "evidence": "Value 87 exceeds threshold 48"
    }
]

results = []

print("Starting Validation Testing...\n")

for test in test_cases:

    observed, message = test_sensor_logic(test["record"])

    result = "PASS" if observed == test["expected"] else "FAIL"

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": result,
        "evidence": test["evidence"]
    })

    print(test["test_id"], "-", test["test_case"])
    print("Expected:", test["expected"])
    print("Observed:", observed)
    print("Result:", result)
    print()

# Save validation results
with open("validation_results.csv", "w", newline="") as file:

    fields = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("Validation testing completed!")
print("Results saved to validation_results.csv")
