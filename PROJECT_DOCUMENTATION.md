# Sensor Monitor (Simulated) – Prototype Documentation

## 1. Project Overview

The Sensor Monitor is a simulated monitoring system developed using Python. It processes sensor readings from CSV files, validates input records, compares sensor values with predefined thresholds, and classifies readings as NORMAL or ALERT.

The purpose of this prototype is to demonstrate basic sensor data processing and monitoring logic without connecting physical sensors.

## 2. Prototype Description

The prototype follows these steps:

1. Reads sensor records from the supplied input dataset.
2. Checks the input records for missing or invalid values.
3. Compares sensor readings with their respective thresholds.
4. Classifies valid readings as NORMAL or ALERT.
5. Saves the processed results in a CSV output file.

### Working Process

Input CSV Data → Input Validation → Threshold Checking → NORMAL / ALERT Classification → Output CSV

## 3. Input Sources

The project uses the supplied internship project resources:

- `practice-data.csv` – Practice sensor dataset.
- `data-dictionary.csv` – Reference for dataset fields.
- `mock-input.json` – Supplied mock input.
- `validation-template.csv` – Validation test reference.

No external or unlicensed datasets were used.

## 4. Assumptions

- Sensor readings are provided through simulated input files.
- Input records follow the supplied dataset format.
- Each sensor reading has an associated threshold.
- Missing or invalid input data is handled through validation.
- Threshold values are used to identify alert conditions.
- The system does not receive readings from physical sensors.

## 5. Design Decisions

- Python was selected for sensor data processing and validation.
- CSV files were used for input and processed output.
- Threshold-based classification was selected for identifying sensor conditions.
- Separate validation tests were implemented to check system behaviour.
- Output files were generated to make the results easy to review.
- The system was kept simple to demonstrate the basic monitoring process.

## 6. Demonstration and Working Output

The prototype was executed successfully using the supplied practice dataset.

The following results were obtained:

- Total records processed: 24
- Normal readings: 11
- Alert readings: 13
- Invalid readings: 0

The processed results were saved in `test_results.csv`.

## 7. Validation and Testing

Three validation test cases were performed.

| Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|
| T01 – Normal input | NORMAL | NORMAL | PASS |
| T02 – Missing or empty input | INVALID | INVALID | PASS |
| T03 – Constraint violation | ALERT | ALERT | PASS |

All three validation test cases passed successfully.

The validation results were saved in `validation_results.csv`.

## 8. Limitations

- The system uses simulated sensor readings.
- No physical sensor or microcontroller is connected.
- Classification depends on predefined threshold values.
- Real-time hardware monitoring is not implemented.
- The prototype does not demonstrate actual hardware communication.

## 9. Conclusion

The Sensor Monitor prototype successfully demonstrates sensor data processing, input validation, threshold checking, and alert classification using Python.

A total of 24 records were processed, and all three validation test cases passed. The project provides a basic demonstration of how a sensor monitoring system can process and classify sensor readings.